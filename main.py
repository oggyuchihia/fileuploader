from flask  import Flask,render_template,request

app=Flask(__name__)

allowed_extensions={"txt", "pdf", "png", "jpg", "jpeg", "gif"}

def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".",1)[1].lower() in allowed_extensions

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/uploader",methods=["GET","POST"])
def uploader():
    if request.method=="POST":
        if "file" not in request.files:
            return render_template("index.html",msg="no file part")
        file=request.files["file"]
        if file.filename == "":
            return render_template("index.html",msg="no selected files")
        if file and allowed_file(file.filename):
            file.save(file.filename)
            return render_template ("index.html",msg="file uploaded succesfully")
        return render_template("index.html",msg="file is not supported ")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)