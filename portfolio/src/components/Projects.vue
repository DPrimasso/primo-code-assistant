<template>
  <section id="projects" class="projects-section py-5" >
    <div class="container">
      <h2>I miei progetti</h2>
      <div class="row">
        <div class="col-md-4" v-for="project in projects" :key="project.title">
          <div class="card mb-4 shadow-sm">
            <div class="card-body">
              <h5 class="card-title">{{ project.title }}</h5>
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
          title: 'Titolo del Progetto 1',
          description: 'Descrizione breve del progetto a cui hai partecipato o che hai realizzato.',
          technologies: 'Vue.js, JavaScript, CSS',
          link: ''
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