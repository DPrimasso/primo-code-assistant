"""
utility_toolkit.py
==================

Raccolta di funzioni “tool-like” ispirate alla specifica fornita.
Tutte le API adottano convenzioni PEP 8 e sono ampiamente documentate.

Per semplicità, la libreria non ha dipendenze esterne (solo stdlib) e
non esegue I/O di rete.  Dove l’effettiva operazione richiesta sarebbe
rischiosa o non portabile (p. es. *run_terminal_cmd*), la funzione
implementa un comportamento *safe* o fornisce uno stub chiaramente
contrassegnato.

Eseguire il modulo come _script_ (`python utility_toolkit.py`) avvia
una breve self-test suite basata sui *doctest* incorporati.
"""

from __future__ import annotations

import fnmatch
import os
import re
import shlex
import shutil
import subprocess
import sys
from difflib import get_close_matches
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Iterable, List, Sequence, Tuple
from agents import Agent, FunctionTool, Runner, RunContextWrapper, function_tool, trace

from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()      # se OPENAI_API_KEY è presente, funziona

# --------------------------------------------------------------------------- #


__all__: Sequence[str] = (
    "read_file",
    "run_terminal_cmd",
    "list_dir",
    "grep_search",
    "edit_file",
    "file_search",
    "delete_file",
    "reapply",
)

# --------------------------------------------------------------------------- #
# Core helpers                                                                #
# --------------------------------------------------------------------------- #


def _is_within_workspace(path: Path, workspace: Path | None = None) -> bool:
    """
    Verifica che *path* appartenga (o sia sotto-cartella) di *workspace*.

    In assenza di *workspace*, si considera la cartella corrente come radice
    del progetto.

    Notes
    -----
    Il controllo riduce il rischio di operazioni distruttive al di fuori
    del repository.
    """
    if workspace is None:
        workspace = Path.cwd().resolve()
    try:
        path.resolve().relative_to(workspace)
        return True
    except ValueError:
        return False


# --------------------------------------------------------------------------- #
# Public API                                                                  #
# --------------------------------------------------------------------------- #


@function_tool
def read_file(
        target_file: str,
        should_read_entire_file: bool,
        start_line_one_indexed: int,
        end_line_one_indexed_inclusive: int,
) -> Tuple[List[str], str]:
    """
    Legge un file restituendo (1) le righe d’interesse e (2) un riassunto
    di quelle escluse.

    Parameters
    ----------
    target_file
        Percorso del file.
    should_read_entire_file
        Se ``True`` ignora gli indici e restituisce tutto il contenuto.
    start_line_one_indexed
        Riga di inizio selezione (contata da 1, inclusiva).
    end_line_one_indexed_inclusive
        Riga finale selezione (contata da 1, inclusiva).

    Returns
    -------
    selected_lines
        Lista delle righe richieste (con terminatore “\\n” preservato).
    summary
        Testo descrittivo delle righe omesse prima/dopo la selezione.

    Raises
    ------
    FileNotFoundError
        Se *target_file* non esiste.
    ValueError
        Se gli indici non sono validi.
    PermissionError
        Se il file non è leggibile.

    Examples
    --------
    >>> Path("demo.txt").write_text("a\\nb\\nc\\nd\\n")
    8
    >>> read_file("demo.txt", False, 2, 3)[0]
    ['b\\n', 'c\\n']
    """
    path = Path(target_file).expanduser()

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if not os.access(path, os.R_OK):
        raise PermissionError(f"Cannot read file: {path}")

    with path.open("r", encoding="utf-8") as fh:
        all_lines: List[str] = fh.readlines()

    n_total = len(all_lines)
    if should_read_entire_file:
        return all_lines, "Full file read as requested."

    if (
            start_line_one_indexed < 1
            or end_line_one_indexed_inclusive < start_line_one_indexed
            or end_line_one_indexed_inclusive > n_total
    ):
        raise ValueError("Invalid line range specified.")

    start_idx = start_line_one_indexed - 1
    end_idx = end_line_one_indexed_inclusive
    selected = all_lines[start_idx:end_idx]

    summary_parts: list[str] = []
    if start_idx:
        summary_parts.append(f"{start_idx} line(s) before selection.")
    if n_total - end_idx:
        summary_parts.append(f"{n_total - end_idx} line(s) after selection.")

    summary = " | ".join(summary_parts) if summary_parts else "No lines omitted."
    return selected, summary


@function_tool
def run_terminal_cmd(
        command: str,
        is_background: bool,
        require_user_approval: bool,
        explanation: str | None = None,
) -> subprocess.Popen | subprocess.CompletedProcess | None:
    """
    Esegue un comando shell in maniera (relativamente) sicura.

    Parameters
    ----------
    command
        Stringa da passare alla shell; verrà scomposta con :pyfunc:`shlex.split`.
    is_background
        ``True`` → esegue in *background* restituendo l'oggetto `Popen`.
    require_user_approval
        Se ``True`` la funzione chiede conferma su *stdin* prima di procedere.
    explanation
        Frase descrittiva (solo per log).

    Returns
    -------
    subprocess.CompletedProcess
        Per esecuzione in *foreground*.
    subprocess.Popen
        Per esecuzione in *background*.
    None
        Se l’utente nega l’autorizzazione (*require_user_approval*).

    Notes
    -----
    * I comandi vengono lanciati con ``shell=False`` a beneficio della
      sicurezza (evita *shell-injection*).
    * Non sono previsti pager: eventuali comandi lunghi potrebbero bloccare
      l’esecuzione; gestirli è responsabilità del chiamante.

    Raises
    ------
    FileNotFoundError
        Se il comando non esiste.
    subprocess.CalledProcessError
        Se il comando in foreground fallisce (``returncode != 0``).

    Examples
    --------
    >>> run_terminal_cmd("echo 'hi'", is_background=False, require_user_approval=False)
    CompletedProcess(args=['echo', 'hi'], returncode=0, ...
    """
    if explanation:
        print(f"[run_terminal_cmd] {explanation}", file=sys.stderr)

    if require_user_approval:
        reply = input(f"Allow execution of '{command}'? [y/N]: ").strip().lower()
        if reply not in {"y", "yes"}:
            print("Execution aborted by user.", file=sys.stderr)
            return None

    args = shlex.split(command)

    if is_background:
        return subprocess.Popen(args)
    else:
        return subprocess.run(args, check=True, capture_output=True, text=True)


@function_tool
def list_dir(relative_workspace_path: str) -> List[str]:
    """
    Restituisce il contenuto (nomi file/dir) di una cartella del workspace.

    Parameters
    ----------
    relative_workspace_path
        Percorso relativo al *root* del workspace.

    Returns
    -------
    list[str]
        Entrate (non ordinate) presenti nella directory.

    Raises
    ------
    FileNotFoundError
        Se il percorso non esiste o non è una directory.
    PermissionError
        Se la directory non è leggibile.

    Examples
    --------
    >>> Path("demo_dir").mkdir(exist_ok=True)
    >>> list_dir("demo_dir")  # doctest: +ELLIPSIS
    []
    """
    path = Path(relative_workspace_path).expanduser()
    if not path.exists() or not path.is_dir():
        raise FileNotFoundError(f"Directory not found: {path}")
    if not os.access(path, os.R_OK):
        raise PermissionError(f"Cannot access directory: {path}")

    return os.listdir(path)


@function_tool
def grep_search(
        query: str,
        case_sensitive: bool,
        *,
        include_pattern: str | None = None,
        exclude_pattern: str | None = None,
        explanation: str | None = None,
        max_matches: int,
) -> List[str]:
    """
    Cerca *query* nei file (stile output `ripgrep`).

    Parameters
    ----------
    query
        Espressione regolare.
    case_sensitive
        ``False`` → esegue ricerca *case-insensitive*.
    include_pattern
        Glob pattern (p. es. ``"*.py"``) per limitare la ricerca.
    exclude_pattern
        Glob pattern da escludere.
    explanation
        Testo descrittivo (utilità di log).
    max_matches
        Limite risultati (default 50).

    Returns
    -------
    list[str]
        Voci formattate ``path:lineno:contenuto``.

    Notes
    -----
    * Non usa *ripgrep* esterno: si basa su `re` e `Path.rglob`.
    * Se *include_pattern* è assente, considera **tutti** i file regolari
      sotto la *cwd* (potenzialmente costoso).

    Examples
    --------
    >>> Path("g.txt").write_text("alpha\\nbeta\\nGamma\\n")
    11
    >>> grep_search("gam", case_sensitive=False, include_pattern="*.txt")
    ['g.txt:3:Gamma']
    """
    if explanation:
        print(f"[grep_search] {explanation}", file=sys.stderr)

    flags = 0 if case_sensitive else re.IGNORECASE
    pattern = re.compile(query, flags)

    cwd = Path.cwd()
    matches: list[str] = []

    def _iter_files() -> Iterable[Path]:
        if include_pattern:
            yield from cwd.rglob(include_pattern)
        else:
            yield from cwd.rglob("*")

    for file_path in _iter_files():
        if not file_path.is_file():
            continue
        if exclude_pattern and fnmatch.fnmatch(file_path.name, exclude_pattern):
            continue

        try:
            with file_path.open("r", encoding="utf-8", errors="ignore") as file:
                for idx, line in enumerate(file, start=1):
                    if pattern.search(line):
                        matches.append(f"{file_path}:{idx}:{line.rstrip()}")
                        if len(matches) >= max_matches:
                            return matches
        except PermissionError:
            continue  # Silenziosamente ignora file non leggibili

    return matches


@function_tool
def edit_file(
        target_file: str,
        instructions: str,
        code_edit: str,
) -> None:
    """
    Applica modifiche puntuali a *target_file* usando la mini-syntax
    indicata dallo *spec* (“// ... existing code ...”).

    Parameters
    ----------
    target_file
        Percorso file da modificare (relativo o assoluto).
    instructions
        Descrizione di alto livello (non utilizzata dalla logica interna,
        ma preservata in cima al file come commento per tracciabilità).
    code_edit
        Stralci di codice con marcatori “// ... existing code ...”.

    Notes
    -----
    * La funzione **non** tenta di eseguire *merge diff* intelligente:
      sostituisce la **prima** occorrenza del segmento racchiuso
      dai marcatori con il contenuto fornito.
    * Nei casi complessi potrebbero essere necessari interventi manuali.

    Raises
    ------
    FileNotFoundError
        Se il file non esiste.
    RuntimeError
        Se i marcatori non vengono trovati.

    Examples
    --------
    >>> Path("e.py").write_text("x = 1\\n# ... existing code ...\\ny = 2\\n")
    41
    >>> snippet = "x = 42\\n// ... existing code ...\\ny = 2"
    >>> edit_file("e.py", "change x", snippet)
    >>> Path("e.py").read_text().splitlines()[0]
    'x = 42'
    """
    path = Path(target_file).expanduser()

    if not path.exists():
        raise FileNotFoundError(target_file)

    original = path.read_text(encoding="utf-8").splitlines(keepends=True)
    marker = "// ... existing code ..."

    # --- parsing code_edit ------------------------------------------------- #
    blocks = [b.strip("\n") for b in code_edit.split(marker)]
    if len(blocks) < 2:
        raise RuntimeError("No marker found in code_edit.")

    # Prima parte = replacement, resto = contesto di ricerca
    replacement = blocks[0]
    search_context = marker.join(blocks[1:]).strip()

    joined_original = "".join(original)

    if search_context and search_context not in joined_original:
        raise RuntimeError("Search context not found in target file.")

    updated_content = joined_original.replace(search_context, replacement, 1)

    # Prepend instructions come commento di tracking
    header = f"# EDIT: {instructions}\n"
    with NamedTemporaryFile("w", delete=False, encoding="utf-8") as tmp:
        tmp.write(header)
        tmp.write(updated_content)

    shutil.move(tmp.name, path)


@function_tool
def file_search(
        query: str,
        *,
        explanation: str | None = None,
        max_results: int,
) -> List[str]:
    """
    Restituisce fino a *max_results* percorsi file “simili” a *query*.

    Parameters
    ----------
    query
        Substring o nome file da cercare in maniera *fuzzy*.
    explanation
        Testo descrittivo per log.
    max_results
        Limite massimo voci restituite.

    Returns
    -------
    list[str]
        Percorsi (str) ordinati per migliore corrispondenza.

    Notes
    -----
    * Implementazione basata su :pyfunc:`difflib.get_close_matches`.
    * In assenza di corrispondenze → lista vuota.

    Examples
    --------
    >>> Path("foo_bar.txt").touch()
    >>> file_search("bar")
    ['foo_bar.txt']
    """
    if explanation:
        print(f"[file_search] {explanation}", file=sys.stderr)

    all_files = [str(p) for p in Path.cwd().rglob("*") if p.is_file()]
    # Prima: path che contengono direttamente la substring (priority 1)
    direct_hits = [p for p in all_files if query.lower() in p.lower()]

    if len(direct_hits) >= max_results:
        return direct_hits[:max_results]

    # Completare con fuzzy
    remaining = [p for p in all_files if p not in direct_hits]
    fuzzy_hits = get_close_matches(query, remaining, n=max_results - len(direct_hits))
    return direct_hits + fuzzy_hits


@function_tool
def delete_file(target_file: str) -> bool:
    """
    Elimina *target_file* dal filesystem (se esiste).

    Parameters
    ----------
    target_file
        Percorso file da rimuovere.

    Returns
    -------
    bool
        ``True`` se il file è stato effettivamente cancellato,
        ``False`` se non esisteva.

    Raises
    ------
    PermissionError
        Se i permessi non lo consentono.

    Examples
    --------
    >>> p = Path("todelete.txt")
    >>> _ = p.write_text("bye")
    >>> delete_file(p)
    True
    >>> delete_file(p)  # già cancellato
    False
    """
    path = Path(target_file).expanduser()
    if not path.exists():
        return False
    if not os.access(path, os.W_OK):
        raise PermissionError(f"Cannot delete {path}")
    path.unlink()
    return True

@function_tool
def write_file(
        target_file: str,
        content: str,
        overwrite: bool,
) -> bool:
    """
    Crea (o sovrascrive) un file di testo con *content*.

    Parameters
    ----------
    target_file
        Percorso del file da creare.
    content
        Testo da scrivere.
    overwrite
        ``True`` → sovrascrive se il file esiste; ``False`` → errore.

    Returns
    -------
    bool
        ``True`` se il file è stato scritto con successo.

    Raises
    ------
    FileExistsError
        Se il file esiste e *overwrite* è ``False``.
    PermissionError
        Se mancano i permessi.
    """
    path = Path(target_file).expanduser()

    # Assicuriamoci che la cartella esista
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists() and not overwrite:
        raise FileExistsError(f"{path} already exists (use overwrite=True).")

    try:
        path.write_text(content, encoding="utf-8")
    except PermissionError as exc:
        raise PermissionError(f"Cannot write to {path}") from exc

    return True

# --------------------------------------------------------------------------- #
# “Smart reapply” placeholder                                                 #
# --------------------------------------------------------------------------- #


@function_tool
def reapply(target_file: str) -> None:
    """
    Applica nuovamente l’ultima modifica salvata a *target_file*.

    Notes
    -----
    Questa funzione funge da **stub**: nella vita reale dovrebbe
    mantenere uno storico patch e re-eseguirle in caso di failure
    dell’operazione *edit_file*.  Qui si limita a lanciare
    `NotImplementedError` per segnalare che il comportamento reale è
    fuori dallo scope della libreria.

    Raises
    ------
    NotImplementedError
        Sempre, finché non sarà implementata.
    """
    raise NotImplementedError(
        "reapply() is stubbed: requires an external patch history."
    )


with open("system_prompt.txt", "r") as f:
    system_prompt = f.read()

agent = Agent(
    name="Primo coding AI Assistant",
    instructions=system_prompt,
    tools=[
        read_file,
        run_terminal_cmd,
        list_dir,
        grep_search,
        edit_file,
        file_search,
        delete_file,
        write_file,
        reapply
    ],
    model="gpt-4.1-2025-04-14"

)


# --------------------------------------------------------------------------- #
# Self-test (doctest)                                                         #
# --------------------------------------------------------------------------- #

async def main():
    result = None
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break

        with trace(workflow_name="Conversation"):
            if result:
                user_input = result.to_input_list() + [{"role": "user", "content": user_input}]
            result = await Runner.run(agent, user_input, max_turns=100)
            print(f"Assistant: {result.final_output}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())