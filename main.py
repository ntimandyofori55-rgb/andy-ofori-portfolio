
from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Andy Ofori | Portfolio</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <style>
            body {
                background: black;
                color: white;
                text-align: center;
                font-family: Arial, sans-serif;
                margin: 0;
                line-height: 1.7;
            }

            header {
                padding: 40px 20px;
                background: #111;
            }

            h1, h2, h3 {
                color: yellow;
            }

            nav {
                background: #222;
                padding: 15px;
                position: sticky;
                top: 0;
            }

            nav a {
                color: yellow;
                margin: 10px;
                text-decoration: none;
                display: inline-block;
            }

            nav a:hover {
                color: white;
            }

            .card {
                background: #222;
                padding: 25px;
                margin: 20px auto;
                border-radius: 15px;
                max-width: 700px;
                width: 85%;
                box-sizing: border-box;
            }

            .profile-icon {
                font-size: 65px;
            }

            .contact-link {
                display: inline-block;
                background: yellow;
                color: black;
                padding: 12px 25px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: bold;
            }

            footer {
                background: #222;
                padding: 20px;
                margin-top: 40px;
            }

            @media (max-width: 600px) {
                nav a {
                    margin: 5px;
                    font-size: 14px;
                }
            }
        </style>
    </head>

    <body>

        <header id="home">
            <h1>ANDY OFORI</h1>
            <p>Cyber Security Student | Cloud Computing</p>
        </header>

        <nav>
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#education">Education</a>
            <a href="#skills">Skills</a>
            <a href="#project">Projects</a>
            <a href="/contact">Contact</a>
        </nav>

        <div class="card">
            <div class="profile-icon">👨‍💻</div>
            <h2>Andy Ofori</h2>
            <p>Cyber Security Student</p>
            <p>University of Mines and Technology (UMaT)</p>
            <p>Project Area: Cloud Computing</p>
        </div>

        <h2>Welcome to My Portfolio</h2>
        <p>Welcome to my personal portfolio website.</p>

        <hr>

        <section id="about">
            <h2>ABOUT ME</h2>

            <div class="card">
                <p>
                    My name is Andy Ofori. I am a Cyber Security
                    student at the University of Mines and
                    Technology (UMaT).
                </p>

                <p>
                    I have a strong interest in technology,
                    cybersecurity, cloud computing and
                    software development.
                </p>

                <p>
                    My goal is to develop practical technical
                    skills and use technology to solve
                    real-world problems.
                </p>
            </div>
        </section>

        <hr>

        <section id="education">
            <h2>MY EDUCATION</h2>

            <div class="card">
                <h3>University of Mines and Technology (UMaT)</h3>
                <p><strong>Programme:</strong> Cyber Security</p>
                <p><strong>Course:</strong> Cloud Computing</p>
                <p>
                    <strong>Academic Interests:</strong>
                    Cybersecurity, Networking and Cloud Technologies
                </p>
            </div>
        </section>

        <hr>

        <section id="skills">
            <h2>MY SKILLS</h2>

            <div class="card">
                <p>Cyber Security</p>
                <p>Cloud Computing</p>
                <p>Python Programming</p>
                <p>Web Development</p>
                <p>Networking</p>
            </div>
        </section>

        <hr>

        <section id="project">
            <h2>MY PROJECTS</h2>

            <div class="card">
                <h3>Project 1: Cloud Computing</h3>
                <p>
                    Learning how cloud computing works
                    and how applications can be hosted online.
                </p>
            </div>

            <div class="card">
                <h3>Project 2: Python Web Development</h3>
                <p>
                    Building websites using Python,
                    Flask and HTML.
                </p>
            </div>
        </section>

        <hr>

        <h2>CONTACT ME</h2>
        <a href="/contact" class="contact-link">Contact Andy</a>

        <footer>
            <p>© 2026 Andy Ofori | Personal Portfolio</p>
            <p>Cloud Computing Project - UMaT</p>
        </footer>

    </body>
    </html>
    """


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        return """
        <html>
        <body style="background:black;color:yellow;
        text-align:center;font-family:Arial;padding:40px">
            <h1>Thank you for contacting Andy!</h1>
            <a href="/" style="color:yellow">Home</a>
        </body>
        </html>
        """

    return """
    <html>
    <body style="background:black;color:yellow;
    text-align:center;font-family:Arial;padding:40px">

        <h1>Contact Andy Ofori</h1>

        <form method="POST">
            <input name="name" placeholder="Your Name" required>
            <br><br>

            <input name="email" type="email"
            placeholder="Your Email" required>
            <br><br>

            <textarea name="message"
            placeholder="Your Message" required></textarea>
            <br><br>

            <button type="submit">Send Message</button>
        </form>

        <br>
        <a href="/" style="color:yellow">Back to Home</a>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
