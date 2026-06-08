from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'datasciencebuddy-secret-key-change-in-production'

# Sample blog posts (in production, these would come from a database)
BLOG_POSTS = [
    {
        "id": 1,
        "title": "Getting Started with Machine Learning in 2025",
        "excerpt": "A beginner-friendly guide to launching your ML journey with the right tools and mindset.",
        "date": "2025-03-15",
        "author": "Data Science Buddy Team",
        "tag": "Machine Learning"
    },
    {
        "id": 2,
        "title": "How to Choose the Right Data Science Tools",
        "excerpt": "With hundreds of frameworks and libraries available, picking the right stack can be overwhelming. Here's our take.",
        "date": "2025-02-28",
        "author": "Data Science Buddy Team",
        "tag": "Tools"
    },
    {
        "id": 3,
        "title": "Data Visualization Best Practices",
        "excerpt": "Learn how to tell compelling stories with your data through effective visualization techniques.",
        "date": "2025-02-10",
        "author": "Data Science Buddy Team",
        "tag": "Visualization"
    },
    {
        "id": 4,
        "title": "From Spreadsheet to Python: A Transition Guide",
        "excerpt": "Making the leap from Excel to Python doesn't have to be painful. Here's a step-by-step roadmap.",
        "date": "2025-01-20",
        "author": "Data Science Buddy Team",
        "tag": "Python"
    },
]


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/services')
def services():
    return render_template('services.html')


@app.route('/blog')
def blog():
    return render_template('blog.html', posts=BLOG_POSTS)


@app.route('/blog/<int:post_id>')
def blog_post(post_id):
    post = next((p for p in BLOG_POSTS if p['id'] == post_id), None)
    if post is None:
        return render_template('404.html'), 404
    return render_template('blog_post.html', post=post)


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name', '')
        email = request.form.get('email', '')
        subject = request.form.get('subject', '')
        message = request.form.get('message', '')
        # In production: send email or save to database
        flash(f'Thank you, {name}! Your message has been received. We\'ll get back to you soon.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
