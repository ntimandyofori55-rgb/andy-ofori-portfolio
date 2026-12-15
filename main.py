
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Andy Ofori | Portfolio</title>

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">

    <style>
        :root {
            --black: #090909;
            --panel: #141414;
            --yellow: #ffcc00;
            --red: #e52b35;
            --white: #ffffff;
            --muted: #aaaaaa;
            --border: rgba(255,255,255,0.10);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            scroll-behavior: smooth;
        }

        body {
            background: var(--black);
            color: var(--white);
            font-family: 'DM Sans', sans-serif;
            line-height: 1.7;
            overflow-x: hidden;
        }

        a {
            text-decoration: none;
            color: inherit;
        }

        .container {
            width: min(1120px, 90%);
            margin: auto;
        }

        /* NAVIGATION */

        header {
            position: sticky;
            top: 0;
            z-index: 1000;
            background: rgba(9,9,9,0.94);
            backdrop-filter: blur(15px);
            border-bottom: 1px solid var(--border);
        }

        .navbar {
            min-height: 75px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .logo {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 23px;
            font-weight: 700;
        }

        .logo span {
            color: var(--yellow);
        }

        .nav-links {
            display: flex;
            gap: 25px;
            list-style: none;
        }

        .nav-links a {
            color: #dddddd;
            font-size: 14px;
            transition: 0.3s;
        }

        .nav-links a:hover,
        .nav-links a.active {
            color: var(--yellow);
        }

        .menu-toggle {
            display: none;
            border: 1px solid var(--yellow);
            background: transparent;
            color: var(--yellow);
            padding: 8px 13px;
            border-radius: 6px;
            cursor: pointer;
        }

        /* HERO */

        .hero {
            min-height: 88vh;
            display: flex;
            align-items: center;
            position: relative;
            background:
                radial-gradient(circle at 80% 35%, rgba(229,43,53,0.15), transparent 30%),
                radial-gradient(circle at 15% 80%, rgba(255,204,0,0.09), transparent 30%);
        }

        .hero-content {
            max-width: 800px;
            padding: 90px 0;
        }

        .eyebrow {
            color: var(--yellow);
            text-transform: uppercase;
            letter-spacing: 4px;
            font-size: 13px;
            font-weight: 700;
        }

        .hero h1 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: clamp(48px, 8vw, 88px);
            line-height: 1.08;
            margin: 22px 0;
        }

        .hero h1 span {
            color: var(--yellow);
        }

        .hero h1 .red {
            color: var(--red);
        }

        .hero-description {
            color: var(--muted);
            max-width: 620px;
            font-size: 18px;
            margin-bottom: 30px;
        }

        .buttons {
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
        }

        .btn {
            display: inline-block;
            padding: 13px 24px;
            border-radius: 6px;
            font-weight: 700;
            transition: 0.3s;
        }

        .btn-yellow {
            background: var(--yellow);
            color: #111;
        }

        .btn-yellow:hover {
            background: white;
            transform: translateY(-4px);
        }

        .btn-outline {
            border: 1px solid var(--red);
            color: white;
        }

        .btn-outline:hover {
            background: var(--red);
            transform: translateY(-4px);
        }

        /* GENERAL SECTIONS */

        section {
            padding: 100px 0;
            scroll-margin-top: 75px;
        }

        .section-heading {
            margin-bottom: 45px;
        }

        .section-heading small {
            color: var(--red);
            text-transform: uppercase;
            letter-spacing: 3px;
            font-weight: 700;
        }

        .section-heading h2 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: clamp(32px, 5vw, 48px);
            margin-top: 8px;
        }

        .section-heading h2 span {
            color: var(--yellow);
        }

        /* ABOUT */

        .about-grid {
            display: grid;
            grid-template-columns: 1fr 1.5fr;
            gap: 45px;
            align-items: center;
        }

        .profile-box {
            min-height: 350px;
            background: linear-gradient(145deg, #222, #101010);
            border: 1px solid var(--border);
            border-bottom: 5px solid var(--red);
            border-radius: 16px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            padding: 25px;
        }

        .profile-icon {
            width: 110px;
            height: 110px;
            border-radius: 50%;
            display: grid;
            place-items: center;
            background: var(--yellow);
            color: #111;
            font-size: 42px;
            font-weight: 700;
            margin-bottom: 20px;
        }

        .profile-box h3 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 24px;
        }

        .profile-box p {
            color: var(--muted);
        }

        .about-text p {
            color: var(--muted);
            margin-bottom: 18px;
        }

        .highlight {
            color: var(--yellow);
            font-weight: 700;
        }

        /* EDUCATION */

        .timeline {
            border-left: 2px solid var(--red);
            margin-left: 10px;
            padding-left: 30px;
        }

        .timeline-card {
            background: var(--panel);
            padding: 25px;
            border: 1px solid var(--border);
            border-radius: 12px;
            margin-bottom: 22px;
            position: relative;
        }

        .timeline-card::before {
            content: "";
            position: absolute;
            left: -39px;
            top: 30px;
            width: 14px;
            height: 14px;
            background: var(--yellow);
            border-radius: 50%;
        }

        .timeline-card h3 {
            color: var(--yellow);
            margin-bottom: 7px;
        }

        .timeline-card p {
            color: var(--muted);
        }

        /* SKILLS */

        .skills-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
        }

        .skill-card {
            background: var(--panel);
            padding: 28px;
            border: 1px solid var(--border);
            border-radius: 12px;
            transition: 0.3s;
        }

        .skill-card:hover {
            transform: translateY(-7px);
            border-color: var(--yellow);
        }

        .skill-number {
            color: var(--red);
            font-family: 'Space Grotesk', sans-serif;
            font-size: 30px;
            font-weight: 700;
        }

        .skill-card h3 {
            margin: 12px 0 5px;
            color: var(--yellow);
        }

        .skill-card p {
            color: var(--muted);
            font-size: 14px;
        }

        /* PROJECTS */

        .projects-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 25px;
        }

        .project-card {
            background: linear-gradient(145deg, #191919, #101010);
            padding: 32px;
            border-radius: 14px;
            border: 1px solid var(--border);
            border-top: 4px solid var(--yellow);
            transition: 0.3s;
        }

        .project-card:hover {
            transform: translateY(-7px);
            border-top-color: var(--red);
        }

        .project-card .project-label {
            color: var(--red);
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 2px;
            text-transform: uppercase;
        }

        .project-card h3 {
            color: var(--yellow);
            font-size: 23px;
            margin: 13px 0;
        }

        .project-card p {
            color: var(--muted);
        }

        /* CONTACT */

        .contact-box {
            background: linear-gradient(120deg, #171717, #101010);
            border: 1px solid var(--border);
            border-radius: 18px;
            padding: 55px 25px;
            text-align: center;
        }

        .contact-box h2 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: clamp(30px, 5vw, 45px);
            margin-bottom: 15px;
        }

        .contact-box h2 span {
            color: var(--yellow);
        }

        .contact-box p {
            color: var(--muted);
            max-width: 600px;
            margin: 0 auto 25px;
        }

        /* FOOTER */

        footer {
            border-top: 1px solid var(--border);
            padding: 25px 0;
            text-align: center;
            color: var(--muted);
            font-size: 13px;
        }

        footer span {
            color: var(--yellow);
        }

        /* ANIMATIONS */

        .reveal {
            opacity: 0;
            transform: translateY(30px);
            transition: opacity 0.7s ease, transform 0.7s ease;
        }

        .reveal.visible {
            opacity: 1;
            transform: translateY(0);
        }

        .top-button {
            position: fixed;
            right: 22px;
            bottom: 22px;
            width: 45px;
            height: 45px;
            border: none;
            border-radius: 50%;
            background: var(--red);
            color: white;
            font-size: 20px;
            cursor: pointer;
            display: none;
            z-index: 900;
        }

        .top-button.show {
            display: block;
        }

        /* MOBILE */

        @media (max-width: 800px) {
            .menu-toggle {
                display: block;
            }

            .nav-links {
                display: none;
                position: absolute;
                top: 75px;
                left: 0;
                width: 100%;
                background: #111;
                flex-direction: column;
                padding: 25px 5%;
                gap: 18px;
                border-bottom: 1px solid var(--border);
            }

            .nav-links.open {
                display: flex;
            }

            .about-grid {
                grid-template-columns: 1fr;
            }

            .skills-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        @media (max-width: 550px) {
            section {
                padding: 70px 0;
            }

            .skills-grid,
            .projects-grid {
                grid-template-columns: 1fr;
            }

            .hero {
                min-height: 75vh;
            }

            .hero-description {
                font-size: 16px;
            }

            .buttons {
                flex-direction: column;
                align-items: flex-start;
            }

            .contact-box {
                padding: 40px 20px;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                scroll-behavior: auto !important;
                transition-duration: 0.01ms !important;
            }
        }
    </style>
</head>

<body>

<header>
    <div class="container navbar">
        <a href="#home" class="logo">ANDY<span>.</span></a>

        <button class="menu-toggle" id="menuToggle" aria-label="Open navigation">
            ☰ MENU
        </button>

        <ul class="nav-links" id="navLinks">
            <li><a href="#home" class="active">Home</a></li>
            <li><a href="#about">About</a></li>
            <li><a href="#education">Education</a></li>
            <li><a href="#skills">Skills</a></li>
            <li><a href="#projects">Projects</a></li>
            <li><a href="#contact">Contact</a></li>
        </ul>
    </div>
</header>

<main>

    <!-- HOME -->
    <section class="hero" id="home">
        <div class="container hero-content reveal">
            <p class="eyebrow">Welcome to my portfolio</p>

            <h1>
                I'M ANDY<br>
                <span>OFORI</span><span class="red">.</span>
            </h1>

            <p class="hero-description">
                Cyber Security Student | Cloud Computing Enthusiast
                | Aspiring Technology Professional at the University
                of Mines and Technology.
            </p>

            <div class="buttons">
                <a href="#projects" class="btn btn-yellow">EXPLORE MY WORK</a>
                <a href="#contact" class="btn btn-outline">CONTACT ME</a>
            </div>
        </div>
    </section>

    <!-- ABOUT -->
    <section id="about">
        <div class="container">
            <div class="section-heading reveal">
                <small>Get to know me</small>
                <h2>About <span>Me</span></h2>
            </div>

            <div class="about-grid reveal">
                <div class="profile-box">
                    <div class="profile-icon">AO</div>
                    <h3>ANDY OFORI</h3>
                    <p>Cyber Security Student</p>
                    <p>UMaT</p>
                </div>

                <div class="about-text">
                    <p>
                        I am Andy Ofori, a student of the University
                        of Mines and Technology (UMaT), studying
                        Cyber Security.
                    </p>

                    <p>
                        I am developing my knowledge and practical
                        skills in technology, with particular interest
                        in Cloud Computing, programming, networking
                        and web development.
                    </p>

                    <p>
                        My goal is to continue learning, build useful
                        projects and grow into a capable technology
                        professional.
                    </p>

                    <p class="highlight">
                        Learning today. Building for tomorrow.
                    </p>
                </div>
            </div>
        </div>
    </section>

    <!-- EDUCATION -->
    <section id="education">
        <div class="container">
            <div class="section-heading reveal">
                <small>My academic journey</small>
                <h2>My <span>Education</span></h2>
            </div>

            <div class="timeline reveal">
                <div class="timeline-card">
                    <h3>University of Mines and Technology</h3>
                    <p>UMaT</p>
                    <p>Programme: Cyber Security</p>
                    <p>Academic interest: Cloud Computing</p>
                </div>
            </div>
        </div>
    </section>

    <!-- SKILLS -->
    <section id="skills">
        <div class="container">
            <div class="section-heading reveal">
                <small>What I am learning</small>
                <h2>My <span>Skills</span></h2>
            </div>

            <div class="skills-grid">
                <div class="skill-card reveal">
                    <div class="skill-number">01</div>
                    <h3>Cyber Security</h3>
                    <p>Learning security principles and digital protection.</p>
                </div>

                <div class="skill-card reveal">
                    <div class="skill-number">02</div>
                    <h3>Cloud Computing</h3>
                    <p>Understanding cloud platforms and cloud services.</p>
                </div>

                <div class="skill-card reveal">
                    <div class="skill-number">03</div>
                    <h3>Python</h3>
                    <p>Building programming knowledge with Python.</p>
                </div>

                <div class="skill-card reveal">
                    <div class="skill-number">04</div>
                    <h3>Web Development</h3>
                    <p>Creating websites with HTML, CSS and JavaScript.</p>
                </div>

                <div class="skill-card reveal">
                    <div class="skill-number">05</div>
                    <h3>Networking</h3>
                    <p>Learning computer networks and communication.</p>
                </div>

                <div class="skill-card reveal">
                    <div class="skill-number">06</div>
                    <h3>Problem Solving</h3>
                    <p>Developing logical thinking and technical skills.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- PROJECTS -->
    <section id="projects">
        <div class="container">
            <div class="section-heading reveal">
                <small>Things I have been building</small>
                <h2>My <span>Projects</span></h2>
            </div>

            <div class="projects-grid">
                <div class="project-card reveal">
                    <p class="project-label">Project 01</p>
                    <h3>Cloud Computing Portfolio</h3>
                    <p>
                        A personal portfolio website built with Flask
                        and hosted online using Render.
                    </p>
                </div>

                <div class="project-card reveal">
                    <p class="project-label">Project 02</p>
                    <h3>Python Web Development</h3>
                    <p>
                        Practical work exploring Python and the
                        development of web applications.
                    </p>
                </div>
            </div>
        </div>
    </section>

    <!-- CONTACT -->
    <section id="contact">
        <div class="container">
            <div class="contact-box reveal">
                <p class="eyebrow">Let's connect</p>

                <h2>Have a project in <span>mind?</span></h2>

                <p>
                    Thank you for visiting my portfolio.
                    I welcome opportunities to learn, collaborate
                    and develop new ideas in technology.
                </p>

                <a href="https://github.com/ntimandyofori55-rgb"
                   target="_blank"
                   rel="noopener"
                   class="btn btn-yellow">
                    VISIT MY GITHUB
                </a>
            </div>
        </div>
    </section>

</main>

<footer>
    <div class="container">
        <p>© <span id="year"></span> ANDY OFORI.</p>
        <p>Designed with <span>passion</span> for technology.</p>
    </div>
</footer>

<button class="top-button" id="topButton" aria-label="Back to top">
    ↑
</button>

<script>
    // Mobile navigation
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    menuToggle.addEventListener("click", function () {
        navLinks.classList.toggle("open");
    });

    navLinks.querySelectorAll("a").forEach(function (link) {
        link.addEventListener("click", function () {
            navLinks.classList.remove("open");
        });
    });

    // Reveal sections smoothly as visitors scroll
    const revealObserver = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.12 });

    document.querySelectorAll(".reveal").forEach(function(element) {
        revealObserver.observe(element);
    });

    // Highlight the active navigation link
    const pageSections = document.querySelectorAll("main section");
    const menuLinks = document.querySelectorAll(".nav-links a");

    const sectionObserver = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                menuLinks.forEach(function(link) {
                    link.classList.toggle(
                        "active",
                        link.getAttribute("href") === "#" + entry.target.id
                    );
                });
            }
        });
    }, { threshold: 0.35 });

    pageSections.forEach(function(section) {
        sectionObserver.observe(section);
    });

    // Back to top button
    const topButton = document.getElementById("topButton");

    window.addEventListener("scroll", function() {
        topButton.classList.toggle("show", window.scrollY > 400);
    });

    topButton.addEventListener("click", function() {
        window.scrollTo({ top: 0, behavior: "smooth" });
    });

    // Automatic copyright year
    document.getElementById("year").textContent =
        new Date().getFullYear();
</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
