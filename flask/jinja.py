#__________________JINJA____________________
#building url dyanmic
#variabel Rule
''' {{ }} expression to print output in html
{%...%} conditions,for loops
{#...#} this is for comment
'''



from flask import Flask,render_template,request,redirect,url_for

app=Flask(__name__)

@app.route("/")
def index():
    return  render_template("index.html")


# @app.route('/successres/<int:score>')
# def success_res(score):
#     # return "The marks you got is" + str(score)  #-> type caste
#     res=""
#     if(score>50):
#         res="PASS"
#     else:
#         res="FAIL"  

#     exp={'Score':score,"res":res}

#     return render_template('result1.html',results= exp)

##--------------------DYANMIC URL_____________________

@app.route('/successres/<int:score>')
def success_res(score):
    # return "The marks you got is" + str(score)  #-> type caste
    res=""
    if(score>50):
        res="PASS"
    else:
        res="FAIL"  

    exp={'Score':score,"res":res}

    return render_template('result1.html',results= exp)


@app.route('/fail/<int:score>')
def fail(score):

    return render_template('result.html',results=score)

@app.route('/submit',methods=["GET","POST"])
def submit():
    totalscore=0
    if(request.method=="POST"):

        science=float(request.form['science'])
        math=float(request.form['math'])
        data_science=float(request.form['data_science'])
        totalscore=(science+math+data_science)/3


        if totalscore >= 50:
            return redirect(url_for('success_res', score=totalscore))
        else:
            return redirect(url_for('fail', score=totalscore))

    else:
        return render_template("getresult.html")


if __name__=="__main__":
    app.run(debug=True)
