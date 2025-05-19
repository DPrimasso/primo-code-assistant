<template>
  <section id="projects" class="projects-section py-5" >
    <div class="container">
      <h2 class="fw-bold mb-4 text-center">I miei progetti</h2>
      <div class="row">
        <div class="col-md-4" v-for="project in projects" :key="project.title">
          <div class="card mb-4 shadow-sm">
            <div class="card-body">
              <h3 class="card-title pb-3">{{ project.title }}</h3>
              <p class="card-text">{{ project.description }}</p>
              <p>
                <strong>Tecnologie:</strong> {{ project.technologies }}
              </p>
              <a v-if="project.link" :href="project.link" target="_blank" class="btn btn-primary">Vai al progetto</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script>
export default {
  name: 'Projects',
  data() {
    return {
      projects: [
        {
          title: 'Primo Code Assistant',
          description: 'Applicazione Python che utilizza le API di OpenAI per fornire supporto di codifica in tempo reale e include un portfolio web basato su Vue.js con layout responsive, caricamento dinamico dei progetti e stili modulari con effetti hover.',
          technologies: 'Python, OpenAI, Vue.js, JavaScript, CSS',
          link: 'https://github.com/DPrimasso/primo-code-assistant/tree/main'
        },
        {
          title: 'Titolo del Progetto 2',
          description: 'Descrizione breve del progetto a cui hai partecipato o che hai realizzato.',
          technologies: 'Python, Flask, MySQL',
          link: ''
        }
      ]
    }
  }
}
</script>