<template>
  <div>
    <Navbar />
    <Sidebar />
    <Hero />
<!--    <Stats />-->
<!--    <Divider />-->
    <About />
    <Divider />
    <Skills />
    <Divider />
    <Experience />
    <Divider />
    <Education />
    <Divider />
    <CTA />
    <Divider />
<!--    <Contact />-->
    <footer class="bg-dark text-light py-5">
      <div class="container">
        <div class="row">
          <div class="col-md-4">
            <h6>Contatti</h6>
            <p>Email: daniele.primasso@gmail.com</p>
            <a :href="linkedin" target="_blank" class="me-3"><i class="fab fa-linkedin fa-2x"></i></a>
            <a :href="github" target="_blank"><i class="fab fa-github fa-2x"></i></a>
          </div>
          <div class="col-md-4">
            <h6>Link utili</h6>
            <ul class="list-unstyled">
              <li><a href="#about" class="text-light">About</a></li>
              <li><a href="#skills" class="text-light">Competenze</a></li>
              <li><a href="#experience" class="text-light">Esperienza</a></li>
              <li><a href="#contact" class="text-light">Contatti</a></li>
            </ul>
          </div>
          <div class="col-md-4">
            <h6>Iscriviti</h6>
            <form>
              <div class="mb-3">
                <input type="email" class="form-control" placeholder="La tua email" />
              </div>
              <button type="submit" class="btn btn-primary">Subscribe</button>
            </form>
          </div>
        </div>
        <hr class="bg-secondary mt-4" />
        <p class="text-center small mb-0">&copy; 2025 Daniele Primasso. Tutti i diritti riservati.</p>
      </div>
    </footer>
  </div>
</template>

<script>
import Navbar from './components/Navbar.vue'
import Sidebar from './components/Sidebar.vue'
import Hero from './components/Hero.vue'
import Stats from './components/Stats.vue'
import Divider from './components/Divider.vue'
import About from './components/About.vue'
import Skills from './components/Skills.vue'
import Experience from './components/Experience.vue'
import Education from './components/Education.vue'
import CTA from './components/CTA.vue'
import Contact from './components/Contact.vue'

export default {
  name: 'App',
  components: {
    Navbar,
    Sidebar,
    Hero,
    Stats,
    Divider,
    About,
    Skills,
    Experience,
    Education,
    CTA,
    Contact
  }
}
</script>