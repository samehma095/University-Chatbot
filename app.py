from flask import Flask, render_template, request, jsonify
from data import courses, tags

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_text = data.get("message", "").lower().strip()
        
        if not user_text:
            return jsonify({"response": "من فضلك اكتب سؤالك."})

        # 1. تحديد نوع السؤال (الزمان، المكان، المحاضرة، السكشن)
        is_asking_location = any(word in user_text for word in tags.get("location_keys", []))
        is_asking_time = any(word in user_text for word in tags.get("time_keys", []))
        is_asking_lecture = any(word in user_text for word in ["محاضره", "محاضرة", "lecture", "المحاضره"])
        is_asking_section = any(word in user_text for word in ["سكشن", "section", "سكاشن", "السكشن"])
        is_asking_staff = any(word in user_text for word in tags.get("staff_keys", []))

      
        found_course_key = None
        for course_key, keywords in tags.items():
          
            if course_key in ["location_keys", "time_keys", "staff_keys", "khaled"]: continue
            
            if any(word in user_text for word in keywords):
                found_course_key = course_key
                break

        # 3. معالجة الرد بناءً على البيانات المتوفرة في الداتا
        if found_course_key:
            course = courses[found_course_key]
            
            # --- الحالة الأولى: السؤال عن المكان (قاعة/مدرج/معمل) ---
            if is_asking_location:
                if is_asking_lecture:
                    loc = course.get('lecture_loc_ar', course.get('lecture_loc', 'غير محدد'))
                    return jsonify({"response": f"📍 مكان محاضرة <b>{course['name_ar']}</b> هو: {loc}"})
                else:
                    res = f"📍 أماكن سكاشن <b>{course['name_ar']}</b> المتاحة:<br><ul>"
                    for s, i in course["sections"].items():
                        res += f"<li><b>سكشن {s}:</b> {i.get('room', 'غير محدد')}</li>"
                    return jsonify({"response": res + "</ul>"})

            # --- الحالة الثانية: السؤال عن الموعد (وقت/ساعة/يوم) ---
            elif is_asking_time:
                # إذا حدد المستخدم أنه يريد موعد "المحاضرة"
                if is_asking_lecture:
                    time = course.get('lecture_time_ar', 'غير مسجل حالياً')
                    loc = course.get('lecture_loc_ar', 'غير محدد')
                    return jsonify({"response": f"🗓️ موعد محاضرة <b>{course['name_ar']}</b> هو:<br> {time} في {loc}"})
                # الافتراضي هو عرض مواعيد "السكاشن"
                else:
                    res = f"🗓️ مواعيد سكاشن <b>{course['name_ar']}</b> المتاحة:<br><ul>"
                    for s, i in course["sections"].items():
                        res += f"<li><b>سكشن {s}:</b> يوم {i['day_ar']} الساعة {i['time']}</li>"
                    return jsonify({"response": res + "</ul>"})

            # --- الحالة الثالثة: السؤال عن المعيدين أو الدكاترة ---
            elif is_asking_staff:
                res = f"👤 الطاقم الأكاديمي لمادة <b>{course['name_ar']}</b>:<br><ul>"
                for s, i in course["sections"].items():
                    res += f"<li><b>سكشن {s}:</b> {i['staff']}</li>"
                return jsonify({"response": res + "</ul>"})

            # --- الحالة الرابعة: ذكر اسم المادة فقط بدون تحديد ---
            else:
                res = f"إليك كامل تفاصيل مادة <b>{course['name_ar']}</b> المتاحة:<br>"
                res += f"🔹 <b>المحاضرة:</b> {course.get('lecture_time_ar', 'غير محدد')} في {course.get('lecture_loc_ar', 'غير محدد')}<br>"
                res += f"🔹 <b>السكاشن:</b> (اسأل عن 'مواعيد السكاشن' لعرض الجدول الكامل)."
                return jsonify({"response": res})

        # 4. رد خاص بالمعيد خالد (إذا لم تذكر مادة)
        if any(word in user_text for word in tags.get("khaled", [])):
            res = "<b>المعيد خالد</b> هو الأفضل! إليك مواعيده في مادة NLP:<br><ul>"
            for s, i in courses["nlp"]["sections"].items():
                if "Khaled" in i["staff"]:
                    res += f"<li><b>سكشن {s}:</b> {i['day_ar']} ({i['time']})</li>"
            return jsonify({"response": res + "</ul>"})

        # 5. الرد في حالة عدم وجود المادة في الداتا
        return jsonify({
            "response": "عذراً، لم أجد تفاصيل لهذه المادة في الداتا. تأكد من كتابة الاسم كما هو (مثلاً: Modeling أو معمارية)."
        })

    except Exception as e:
        return jsonify({"response": f" حدث خطأ تقني: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)