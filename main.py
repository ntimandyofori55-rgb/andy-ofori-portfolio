
from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Andy Ofori Portfolio</title>
    </head>
    <body style="background:black;color:white;text-align:center;font-family:Arial;padding:40px">

        <h1 style="color:yellow">ANDY OFORI</h1>

<nav style="background:#222; padding:15px;">

    <a href="#home" style="color:yellow; margin:10px;">Home</a>

    <a href="#about" style="color:yellow; margin:10px;">About</a>

    <a href="#education" style="color:yellow; margin:10px;">Education</a>

    <a href="#skills" style="color:yellow; margin:10px;">Skills</a>

    <a href="#project" style="color:yellow; margin:10px;">Projects</a>

    <a href="/contact" style="color:yellow; margin:10px;">Contact</a>

</nav>

        <div style="background:#222; padding:20px; border-radius:15px; max-width:400px; margin:auto;">

    <div style="font-size:70px;">👨‍💻</div>

    <h2 style="color:yellow">Andy Ofori</h2>

    <p>Cyber Security Student</p>

    <p>University of Mines and Technology (UMaT)</p>

    <p>Project Area: Cloud Computing</p>

</div>
        <h2>Welcome to My Portfolio</h2>
        <p>Cyber Security Student | UMaT</p>
        <p>Project Work: Cloud Computing</p>

        <hr>

        <h2 style="color:yellow">About Me</h2>
        <p>I am Andy Ofori, a student interested in technology.</p>

        <hr>

        <h2 style="color:yellow">My Education</h2>
        <p>University: UMaT</p>
        <p>Programme: Cyber Security</p>

        <hr>

        <h2 style="color:yellow">MY SKILLS</h2>
        <p>Cyber Security</p>
        <p>Cloud Computing</p>
        <p>Python Programming</p>
        <p>Web Development</p>
        <p>Networking</p>

        <hr>

        <h2 style="color:yellow">Project Work</h2>
        <p>Cloud Computing</p>

        <br>

<hr>

<h2 style="color:yellow">MY PROJECTS</h2>

<div style="background:#222; padding:20px; margin:15px; border-radius:12px;">

    <h3 style="color:yellow">Project 1: Cloud Computing</h3>

    <p>Learning how cloud computing works
    and how applications can be hosted online.</p>

</div>

<div style="background:#222; padding:20px; margin:15px; border-radius:12px;">

    <h3 style="color:yellow">Project 2: Python Web Development</h3>

    <p>Building websites using Python, Flask and HTML.</p>

</div>

<hr>

        <a href="/contact" style="color:yellow">Contact Me</a>

    </body>
    </html>
    """

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        return "<h1>Thank you for contacting Andy!</h1><a href='/'>Home</a>"

    return """
    <html>
    <body style="background:black;color:yellow;text-align:center;font-family:Arial;padding:40px">
        <h1>Contact Andy Ofori</h1>
        <form method="POST">
            <input name="name" placeholder="Your Name" required><br><br>
            <input name="email" type="email" placeholder="Your Email" required><br><br>
            <textarea name="message" placeholder="Your Message" required></textarea><br><br>
            <button type="submit">Send Message</button>
        </form>
        <br>
        <a href="/" style="color:yellow">Back to Home</a>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
