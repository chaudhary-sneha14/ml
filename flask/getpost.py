from flask import Flask,render_template,request

app=Flask(__name__)

@app.route("/")
def index():
    return  render_template("index.html")

@app.route("/about")
def about():
    return render_template('about.html')

@app.route('/form',methods=['GET',"POST"])
def form():
    if request.method=='POST':
        name=request.form['name']
        return f'Hello {name}'
    return render_template("form.html")

@app.route('/submit',methods=['GET',"POST"])
def submit():
    if request.method=='POST':
        name=request.form['name']
        return f'Hello {name} submit successfully'
    return render_template("form.html")

#variabel Rule
@app.route('/success/<score>')
def success(score):
    return "The marks you got is" + score


#__________________JINJA____________________
#building url dyanmic
#variabel Rule
''' {{ }} expression to print output in html
{%...%} conditions,for loops
{#...#} this is for comment
'''
#dyanmic display

@app.route('/int/success/<int:score>')
def int_success(score):
    # return "The marks you got is" + str(score)  #-> type caste
    res=""
    if(score>50):
        res="PASS"
    else:
        res="FAIL"  

    return render_template('result.html',results=res)


@app.route('/successres/<int:score>')
def success_res(score):
    # return "The marks you got is" + str(score)  #-> type caste
    res=""
    if(score>50):
        res="PASS"
    else:
        res="FAIL"  

        exp={'Score':score,"res":res}

    return render_template('result1.html',expression= exp)


if __name__=="__main__":
    app.run(debug=True)

 
