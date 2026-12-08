import os, random
from flask import Flask, render_template, redirect, url_for, session, request, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "development-only-change-before-deploying")

# Each row: topic, title, explanation, tips, reminder, check question, options, correct option index.
RAW = [
("Cybersecurity basics","What cybersecurity means","Cybersecurity protects devices, accounts, networks and information from misuse or damage.",["Protect information and devices.","Use safe habits every day.","Know where to report suspicious activity."],"Security is part of everyday digital life.","What best describes cybersecurity?",["Protecting digital systems and information","Making websites attractive","Increasing internet speed","Repairing hardware"],0),
("Cybersecurity basics","Why online safety matters","Personal information can be misused when exposed. Small habits reduce account and privacy risks.",["Think before sharing information.","Keep devices and apps updated.","Pause when a message creates urgency."],"A quick check can prevent a bigger problem.","Which is a sensible safety habit?",["Share passwords with friends","Verify unexpected requests before responding","Ignore updates forever","Reuse every password"],1),
("Cybersecurity basics","The security triad","Confidentiality, integrity and availability are three core goals of information security.",["Confidentiality limits access to approved people.","Integrity keeps information accurate.","Availability means information is accessible when needed."],"These goals help explain security controls.","Which goal focuses on information accuracy?",["Confidentiality","Availability","Integrity","Convenience"],2),
("Accounts and passwords","Creating strong passwords","Strong passwords are long, unique and difficult to guess. A password manager can help.",["Use a different password for each important account.","Prefer long passphrases.","Never share passwords in messages."],"Length and uniqueness matter.","Which password practice is safest?",["Reuse one password","Use a long, unique password for each account","Use your birthday","Post it publicly"],1),
("Accounts and passwords","Password managers","A reputable password manager stores unique passwords in an encrypted vault protected by a master password.",["Choose a reputable manager.","Protect its master password.","Enable MFA where available."],"A manager reduces the need to remember many passwords.","What is a key benefit of a password manager?",["It makes accounts public","It removes updates","It helps create and store unique passwords","It guarantees no compromise"],2),
("Accounts and passwords","Multi-factor authentication","MFA asks for another proof of identity in addition to a password, such as an authenticator approval or security key.",["Turn on MFA for important accounts.","Never approve a sign-in you did not start.","Keep recovery methods current."],"Treat unexpected approval prompts carefully.","What does MFA add to sign-in?",["A second verification factor","A profile photo","Faster internet","Daily automatic reset"],0),
("Phishing and scams","Recognising phishing","Phishing tries to trick people into revealing information, opening unsafe files or visiting deceptive websites.",["Check the sender carefully.","Be cautious with unexpected links and attachments.","Verify unusual requests separately."],"A familiar logo does not prove a message is genuine.","What is a common phishing sign?",["An expected message from a known contact","An urgent unexpected request to verify account details","A bookmarked official site","A routine app-store update"],1),
("Phishing and scams","Checking links safely","A deceptive link may display one address while leading somewhere else. Avoid entering information after unexpected links.",["Read the domain carefully.","Use the official app or known address.","Be cautious with shortened links."],"Navigate independently when in doubt.","What should you do with an unexpected account-warning link?",["Open it quickly","Forward it to everyone","Visit the service through its official app or known address","Enter your password"],2),
("Phishing and scams","Social engineering","Social engineering uses pressure, impersonation or manipulation to persuade someone to reveal information or act unsafely.",["Be wary of secrecy and urgency.","Verify identity independently.","Ask a trusted person if unsure."],"Legitimate organisations should allow time to verify unusual requests.","Which tactic is common in social engineering?",["Clear privacy settings","Pressure to act immediately and keep it secret","A calendar reminder","A normal update"],1),
("Safe browsing","HTTPS and website trust","HTTPS encrypts the connection between browser and website. It does not prove the website itself is honest.",["Check the exact domain.","Use official websites for sensitive tasks.","Treat unexpected downloads cautiously."],"A secure connection is not a guarantee of legitimacy.","What does HTTPS mainly indicate?",["The site is guaranteed trustworthy","The connection is encrypted","There are no ads","The device cannot get malware"],1),
("Safe browsing","Downloads and extensions","Files and browser extensions can request access to data or device features. Install only what you need from trusted sources.",["Review permissions.","Avoid pirated software.","Remove extensions you no longer use."],"Broad access requests deserve extra scrutiny.","What is safest for browser extensions?",["Install every popular extension","Use needed extensions from trusted sources and review permissions","Disable updates","Share your browser profile"],1),
("Safe browsing","Public Wi-Fi","Public Wi-Fi is convenient, but avoid sensitive tasks on networks you do not trust and confirm the network name.",["Avoid unknown networks.","Use HTTPS websites and official apps.","Turn off automatic joining of unknown networks."],"A familiar-looking network name can be imitated.","What is a sensible public Wi-Fi habit?",["Join any strongest signal","Turn off device security","Confirm the network name and avoid sensitive tasks on untrusted Wi-Fi","Share files with everyone"],2),
("Device protection","Keeping software updated","Updates often fix security weaknesses. Install updates through official settings or app stores.",["Enable automatic updates when practical.","Update browsers and apps.","Restart when required."],"Updates are a routine safety habit.","Why are security updates important?",["They always add games","They can fix known security weaknesses","They make passwords unnecessary","They stop all scams"],1),
("Device protection","Screen locks and encryption","A screen lock prevents casual access. Device encryption helps protect stored information if a device is lost.",["Use a strong screen lock.","Enable built-in encryption where available.","Keep recovery information safe."],"Physical device security matters too.","What is the purpose of a screen lock?",["Improve camera quality","Prevent all spam","Help stop unauthorised device access","Increase storage"],2),
("Device protection","Backups","Backups are separate copies of information that help restore files after deletion, device failure or some security incidents.",["Back up important files regularly.","Keep a backup separate from your main device.","Test that files can be restored."],"A backup is useful only if it restores correctly.","Why test a backup?",["Make files public","Confirm files can be restored","Remove updates","Share passwords"],1),
("Privacy and data","Personal information","Personal information can include your name, address, phone number, school details, location, photos and account identifiers.",["Share only what is necessary.","Check privacy settings.","Think before publishing."],"Information that seems harmless alone can reveal more when combined.","Which is personal information?",["A generic weather forecast","A maths formula","Your home address","A blank document"],2),
("Privacy and data","App permissions","Apps may request camera, microphone, contacts or location access. Permissions should match the app's purpose.",["Review permissions regularly.","Deny access that is not needed.","Change permissions in device settings."],"Some devices allow access only while an app is in use.","A calculator requests your contacts. What should you do?",["Allow automatically","Review and deny the unnecessary permission","Post contacts online","Disable screen lock"],1),
("Privacy and data","Digital footprint","Your digital footprint is the trail of information created by online activity, including posts, comments and shared content.",["Pause before posting.","Review old public content.","Remember screenshots and copies can remain."],"Deleting a post does not guarantee every copy disappears.","What is a digital footprint?",["The physical size of a laptop","A record of online activity and shared information","A type of antivirus","A Wi-Fi password"],1),
("Malware awareness","Understanding malware","Malware is software designed to harm, disrupt or gain unauthorised access to systems. Examples include viruses, spyware and ransomware.",["Install from trusted sources.","Keep security tools updated.","Avoid unexpected attachments."],"Knowing categories helps people recognise warning signs.","What is malware?",["Software designed to harm or misuse systems","A normal update","A password vault","A monitor"],0),
("Malware awareness","Ransomware awareness","Ransomware can block access to data or systems and demand payment. Backups and cautious browsing reduce risk.",["Keep separate backups.","Update software.","Report suspicious activity promptly."],"Follow trusted support guidance if an infection is suspected.","Which measure helps recovery from ransomware?",["Reuse passwords","Keep separate, tested backups","Disable updates","Post account details publicly"],1),
("Malware awareness","Suspicious files","If a file seems suspicious, do not open it. Use trusted security tools and ask a responsible support person for help.",["Do not open or forward it.","Report where it came from.","Follow your school's or organisation's process."],"You do not need to inspect a suspicious file yourself.","What should you do with an unexpected suspicious attachment?",["Open it to identify it","Send it to friends","Do not open it; report through a trusted channel","Disable security software"],2),
("Networks and connections","Home router security","A router connects devices. Changing default admin credentials and updating router firmware can improve home network security.",["Use a strong router admin password.","Use modern Wi-Fi security settings.","Update firmware using manufacturer instructions."],"Router settings affect connected devices.","Which action improves home router security?",["Keep default credentials","Share admin password publicly","Change default credentials and install trusted updates","Turn off Wi-Fi encryption"],2),
("Networks and connections","Bluetooth and nearby sharing","Wireless features are useful, but unnecessary discoverability can expose a device to unwanted connection requests.",["Turn Bluetooth off when not needed.","Pair only with recognised devices.","Decline unexpected requests."],"A connection request should make sense before approval.","How should you handle an unexpected Bluetooth pairing request?",["Accept immediately","Decline unless you can verify the device and reason","Share your unlock code","Turn off screen lock"],1),
("Networks and connections","Network basics","A network lets devices communicate. Home, school and internet networks have different scopes.",["Use only networks you are allowed to access.","Follow approved network rules.","Ask an administrator about unfamiliar warnings."],"Only access systems when you have permission.","What is a computer network?",["Connected devices that can communicate","A keyboard key","A password type","A brightness setting"],0),
("Responding safely","Suspicious messages","Avoid clicking links or replying to suspicious messages. Report them using built-in tools or a trusted support contact.",["Do not interact with suspicious links.","Use report options where available.","Tell a trusted person if affected."],"Reporting helps support teams respond.","What is a good first response to a suspicious message?",["Click to investigate","Reply with personal details","Avoid interacting and report through a trusted channel","Forward to all contacts"],2),
("Responding safely","If an account may be compromised","Use the official service to secure an account, change its password from a trusted device and review active sessions.",["Use the official recovery process.","Change reused passwords elsewhere.","Enable MFA and review recovery details."],"Contact official support if you cannot regain access.","Where should you begin if an account may be compromised?",["A random recovery link","The service's official recovery page or app","A stranger on social media","A public forum with your password"],1),
("Responding safely","Reporting online harm","Threats, impersonation, harassment and suspicious account activity should be reported to the platform and, when appropriate, a trusted adult or local authority.",["Save relevant information without resharing harmful content.","Use platform reporting tools.","Seek help from a trusted person."],"You do not have to handle an online safety issue alone.","What is appropriate for online harassment?",["Retaliate publicly","Share private information","Use reporting tools and seek trusted support","Ignore every safety concern"],2),
("Ethics and careers","Ethical cybersecurity","Ethical security work requires permission, a clear scope and respect for privacy and the law.",["Get explicit permission first.","Work only within agreed scope.","Report findings responsibly."],"Curiosity is valuable, but permission is essential.","What is required before testing someone else's system?",["A guess that it is okay","Explicit permission and an agreed scope","Public Wi-Fi","A social media follow"],1),
("Ethics and careers","Responsible disclosure","Responsible disclosure means reporting a security issue privately through an appropriate channel and allowing time for a safe response.",["Use official security contact channels.","Share only details needed to explain the issue.","Avoid publishing sensitive details prematurely."],"The goal is to help protect users.","What is the goal of responsible disclosure?",["Expose user data publicly","Help the organisation address an issue safely","Sell account access","Test unrelated systems"],1),
("Ethics and careers","Cybersecurity career paths","Roles include security analyst, incident responder, security engineer, awareness trainer and digital forensics specialist.",["Build networking and operating-system foundations.","Practise in legal learning labs.","Document projects and explain decisions."],"Communication and ethical judgement matter in every role.","Which is a useful beginner foundation?",["Avoid networks","Learn networking, operating systems and safe practices","Test random public websites","Collect other people's passwords"],1),
]
LESSONS = [{"topic":r[0],"title":r[1],"body":r[2],"tips":r[3],"remember":r[4],"check":r[5],"options":r[6],"answer":r[7]} for r in RAW]
QUESTIONS = [{"id":i+1,"question":r[5],"options":r[6],"answer":r[7],"explanation":r[2]} for i,r in enumerate(RAW)]

def done_set():
    return set(session.get("done", []))

def unlocked_stage():
    done = done_set()
    return min(10, 1 + sum(all((s-1)*3+j in done for j in (1,2,3)) for s in range(1,10)))

@app.route("/")
def home():
    done, unlocked, stages = done_set(), unlocked_stage(), []
    for s in range(1,11):
        items=[]
        for idx in range((s-1)*3, s*3):
            r=LESSONS[idx]
            items.append({"id":idx+1,"title":r["title"],"topic":r["topic"],"done":idx+1 in done,"locked":s>unlocked})
        stages.append({"number":s,"lessons":items,"locked":s>unlocked,"complete":all(x["done"] for x in items)})
    return render_template("index.html",page="home",stages=stages,completed=len(done),total=30)

@app.route("/lesson/<int:n>")
def lesson(n):
    if not 1 <= n <= 30: return redirect(url_for("home"))
    stage=(n-1)//3+1
    if stage > unlocked_stage():
        flash("Complete the earlier stage to unlock this lesson.")
        return redirect(url_for("home"))
    return render_template("index.html",page="lesson",lesson=LESSONS[n-1],n=n,stage=stage,completed=n in done_set())

@app.post("/complete/<int:n>")
def complete(n):
    if 1 <= n <= 30 and (n-1)//3+1 <= unlocked_stage():
        d=done_set(); d.add(n); session["done"]=sorted(d); flash("Lesson marked complete!")
    return redirect(url_for("home"))

@app.route("/quiz",methods=["GET","POST"])
def quiz():
    if request.method=="POST":
        ids=session.get("quiz_ids",[])
        if not ids: flash("Start a new quiz first."); return redirect(url_for("home"))
        results=[]; score=0
        for qid in ids:
            q=QUESTIONS[qid-1]; raw=request.form.get(str(qid))
            selected=int(raw) if raw is not None else None
            correct=selected == q["answer"]; score += int(correct)
            results.append({"question":q["question"],"correct":correct,"correct_label":q["options"][q["answer"]],"explanation":q["explanation"]})
        session.pop("quiz_ids",None)
        return render_template("index.html",page="results",results=results,score=score,total=5)
    previous=set(session.get("previous_quiz_ids",[]))
    pool=[q["id"] for q in QUESTIONS if q["id"] not in previous]
    if len(pool)<5: pool=[q["id"] for q in QUESTIONS]
    chosen=random.sample(pool,5)
    session["previous_quiz_ids"]=chosen; session["quiz_ids"]=chosen
    return render_template("index.html",page="quiz",questions=[QUESTIONS[i-1] for i in chosen])

@app.post("/reset")
def reset():
    session.clear(); flash("Temporary guest progress has been reset.")
    return redirect(url_for("home"))

if __name__=="__main__":
    app.run(debug=True)
