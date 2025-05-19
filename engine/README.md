# Engine

> GraphQL CRUD engine for **User** and **Project** entities built with Node.js, TypeScript, and Apollo Server.

---

## ✨ Features

1. **GraphQL API** powered by Apollo Server v3.
2. **CRUD operations** for `User` and `Project` types.
3. **TypeScript** for type-safety and DX.
4. **Eslint + Prettier** pre-configured for consistent code style.
5. **Environment variables** via `dotenv` (e.g. to change the port).
6. **In-memory datastore** – quick to start; swap for a real DB when ready.

> ⛑️  NOTE The in-memory arrays are *not* persisted. They are perfect for demos and unit tests but you should plug in a real database (e.g. PostgreSQL + Prisma) for production.

---

## 📂 Project Structure

```
engine/
├── node_modules/
├── src/
│   ├── index.ts          # Entry point – starts Apollo Server
│   ├── schema.ts         # GraphQL SDL definitions
│   ├── resolvers/        # Resolver functions (business logic)
│   │   └── index.ts
│   └── types.ts          # Shared TypeScript interfaces
├── .eslintrc.json        # Lint configuration
├── .prettierrc           # Prettier configuration
├── tsconfig.json         # TypeScript compiler settings
├── package.json          # NPM metadata & scripts
└── README.md             # (this file)
```

---

## 🚀 Quick Start

1. **Install dependencies**

   ```bash
   cd engine
   npm install
   ```

2. **Start the dev server**

   ```bash
   npm run dev
   ```

   The server will start on [`http://localhost:4000`](http://localhost:4000) by default.

3. **Open GraphQL Playground**

   Visit the URL printed in the console (`/graphql` is implicit with Apollo Server v3). You can now run queries & mutations.

---

## 🛠️ Example Operations

### 1. Create a User

```graphql
mutation {
  createUser(name: "Alice", email: "alice@example.com") {
    id
    name
    email
  }
}
```

### 2. List Users

```graphql
query {
  users {
    id
    name
    email
  }
}
```

### 3. Create a Project for a User

```graphql
mutation {
  createProject(
    name: "AI Assistant"
    description: "GraphQL example project"
    ownerId: "<USER_ID>"
  ) {
    id
    name
    owner {
      id
      name
    }
  }
}
```

> Replace `<USER_ID>` with the ID returned from `createUser`.

### 4. Update / Delete

Use `updateUser`, `deleteUser`, `updateProject` and `deleteProject` similarly – all resolvers return the updated entity or `Boolean` on success.

---

## 🧩 Extending the Project

1. **Persist data** – swap the in-memory arrays with a database layer (e.g. Prisma Client).
2. **Authentication & Authorization** – add middleware in `context` to validate JWT or session cookies.
3. **Validation** – integrate [GraphQL Shield](https://github.com/dimatill/graphql-shield) or custom directives for field-level rules.
4. **Testing** – add Jest tests for resolvers; Apollo provides [mocking utilities](https://www.apollographql.com/docs/apollo-server/testing/testing/).

---

## 📜 Scripts

| Command         | Description                             |
| --------------- | --------------------------------------- |
| `npm run dev`   | Start server with hot-reload (ts-node)  |
| `npm run build` | Transpile TypeScript to `dist/`         |
| `npm start`     | Run compiled JS from `dist/`            |
| `npm run lint`  | Run ESLint over all `src/**/*.{ts,tsx}` |

---

## 📄 License

[MIT](./LICENSE) © Your Name
