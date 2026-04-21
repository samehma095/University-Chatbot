import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import make_pipeline
from data import training_sentences, labels, courses

# بناء وتدريب الموديل
model = make_pipeline(TfidfVectorizer(), LinearSVC())
model.fit(training_sentences, labels)

def is_arabic(text):
    return bool(re.search(r'[\u0600-\u06FF]', text))

def get_bot_response(user_input):
    user_input_low = user_input.lower()
    lang_ar = is_arabic(user_input)
    
   
    predicted_label = model.predict([user_input_low])[0]
    
   
    if any(w in user_input_low for w in ["modeling", "محاكاة"]): predicted_label = "modeling"
    elif any(w in user_input_low for w in ["nlp", "طبيعية"]): predicted_label = "nlp"
    elif any(w in user_input_low for w in ["architecture", "معمارية"]): predicted_label = "architecture"

    course = courses.get(predicted_label)
    if not course:
        return "Sorry, I couldn't find this course." if not lang_ar else "عذراً، لم أجد معلومات لهذه المادة."

   
    if any(w in user_input_low for w in ["مكان", "فين", "قاعة", "معمل", "where", "location", "room", "place"]):
        if any(w in user_input_low for w in ["سكشن", "section", "lab"]):
           
            room = course['sections']['A']['room']
            return f"The <b>{course['name']}</b> section is in: <b>{room}</b>" if not lang_ar else f"سكشن <b>{course['name_ar']}</b> في: <b>{room}</b>"
        else:
            loc = course['lecture_loc'] if not lang_ar else course['lecture_loc_ar']
            return f"The <b>{course['name']}</b> lecture is in: <b>{loc}</b>" if not lang_ar else f"محاضرة <b>{course['name_ar']}</b> في: <b>{loc}</b>"

   
    if any(w in user_input_low for w in ["امتى", "وقت", "ميعاد", "جدول", "سكشن", "when", "time", "schedule", "section"]):
        res = f"Schedule for <b>{course['name']}</b>:<br><ul>" if not lang_ar else f"مواعيد <b>{course['name_ar']}</b>:<br><ul>"
        for sec, info in course['sections'].items():
            if lang_ar:
                res += f"<li>سكشن {sec}: يوم {info['day_ar']} الساعة {info['time']}</li>"
            else:
                res += f"<li>Sec {sec}: {info['day']} @ {info['time']}</li>"
        return res + "</ul>"

   
    if any(w in user_input_low for w in ["who", "doctor", "staff", "مين", "دكتور"]):
        instructors = ", ".join(course['instructors'])
        return f"Instructors for {course['name']}: {instructors}" if not lang_ar else f"طاقم تدريس {course['name_ar']}: {instructors}"

    return "How can I help you with this course?" if not lang_ar else "كيف يمكنني مساعدتك بخصوص هذه المادة؟"