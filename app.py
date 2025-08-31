
from flask import Flask, render_template
import random

app = Flask(__name__)

# 🎭 Funny Subjects
subjects = [
    "Bihar News Lalu ji Hamen chhod kar chale gaye pubg khelne",
    "Naya News Lalu ji ne kal sadi kiya Patni ka name modi ji",
    "Taja Khabar Modi ji kal batroom me fas gaye the darwaja Lalu ji ne band kiya tha",
    "Breaking News Nitish ji kal bihar ghumenge ye dekhane inhone bihar ko kitna Barbad kiya he",
    "Modi ji kal bol rhe the abki bar Lalu sarkar",
    "Breaking News boyfriend ko Kiss nhi dene par gf ko 2 din ka Jel hoga",
    "Abhi ka NewsPati ko kiss nhi dene par wife ko 4 din ki saja",
    "Taja Khabar Pakistan ke log google par search kar rhe he India ko kese haraye",
    "Bihar News Es bar Modi jitne par har ladhke ko ek gf free",
    "Taja khabar Es bar Lalu jitne par har ladhke ko ek Russion free",
    "Taja News Bihar ke ladhke ko Arkeshta dekhane se koi nhi rok sakta",
    "Lalu ji ko vote dene par har ladhki ko ek gf free",
    "Cort ka Adesh he ki ek ladhka 2 gf rakha sakta he",
    "Cort ka Adesh he ek ladhki 2 bf rakha sakti he",
    "Taja khabar he Es bar Nitish jit gaya samjho pura bihar ka pull gir gaya",
    "Taja khabar bhabi ko akha marne par one month recharge free",
    "Abhi ka news Bhabi ka khayal rakhana devar ka hak banta he",
    "Aaj Supreme Cort ne kaha Agar patni jayada bolti he to Sali se Sadi kar sakte he",
    "Abhi ka News Bhabi ka hak banta he apni behen ka number devar ko dene ka",
    "Bihar News Viva me student bola: 'Sir mujhe sab aata hai, bas aap question change kar dijiye'.",
    "News 10th Exam ke baad sab books wapas kar dete hain, par pyar wali diary apne pass hi rakhte hain.",
    "Collage News College canteen ki chai – doodh kam, friendship zyada.",
    "Patna ka naya flyover Google Maps me complete ho gaya, ground pe abhi puja chalu hua he",
    "Bihari student ne school bag me 2 kilo aaloo daal diya – bola “Lunch bhi aur body bhi ban jayega",
    "Bihar ke ek student ne exam me likh diya – “Sorry Sir, Question Paper galat tha, isliye exam nhi likha”.",
    " Taja khabar Ek Bihari ladke ne English exam me likh diya – “Bihar is great, because Litti Chokha never late”",
    "patna Hostel me ek student ne WiFi password badal diya – “litti chokha”.",
    " Aaj ka khabar  bihari ladke ne girlfriend ko bola – “Tu meri syllabus hai… poora karna mushkil, par chhodna bhi nahi hai”",
    " bihari Student ne exam me likha – “Question galat hai, mera answer sahi hai.”",
    "bihar ke student ne Sir, ko bola sir attendance ka online recharge hota hai kya?",
    "Breaking news Bihar ke student ne apne bag me tiffin ke jagah kukar le gaya or bola hamare yaha esa hi hota he",
    "Ek bihar ke school me Smart TV me Mirza Pur student ne laga diya tha",

]



@app.route("/")
def index():
    subject = random.choice(subjects)

    news = f"{subject}!"
    return render_template("index.html", news=news)

if __name__ == "__main__":
    app.run(debug=True)
