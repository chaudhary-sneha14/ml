from flask import Flask,render_template

'''It create instance of the flask class
which will give you WSGI(web Server Gateway Interface) application'''

app=Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to flask"

@app.route("/about")
def about():
    return "about page"

@app.route("/html")
def html():
    return "<html><H1>write using html <H1/></html>"

@app.route("/html_index")
def html_index():
    return render_template('index.html')



if __name__=="__main__":
    app.run(debug=True)  #debug = true means no need to start server again and again  Restarts server automatically on code change