# data.py

courses = {
    "modeling": {
        "name": "Modeling and Simulation",
        "name_ar": "المحاكاة والنمذجة",
        "lecture_loc": "Hall 3",
        "lecture_loc_ar": "مدرج 3",
        "lecture_time_ar": "الأحد الساعة 01:00 ظهرًا",
        "sections": {
            "A": {"staff": "Eman Salah Salem Ahmed", "day_ar": "السبت", "time": "11:00-12:30", "room": "Lab 1"},
            "B": {"staff": "Eman Salah Salem Ahmed", "day_ar": "السبت", "time": "09:00-10:30", "room": "Lab 1"},
            "B1": {"staff": "Mariam Ahmed Mohamed Elmorshedy", "day_ar": "الأحد", "time": "11:00-12:30", "room": "Lab 2"},
            "B2": {"staff": "Doaa Mostafa Ibrahim Darwish", "day_ar": "السبت", "time": "09:00-10:30", "room": "Lab 3"},
            "B3": {"staff": "Tuga Ahmed Abd Elhamed Elbillihy", "day_ar": "السبت", "time": "11:45-12:30", "room": "Lab 5"},
            "B5": {"staff": "Aya El-sayed El-metwally", "day_ar": "الاثنين", "time": "12:30-13:30", "room": "Lab 4"},
            "C": {"staff": "Eman Salah Salem Ahmed", "day_ar": "السبت", "time": "13:30-14:30", "room": "Lab 1"},
            "C1": {"staff": "Tuga Ahmed Abd Elhamed Elbillihy", "day_ar": "الأحد", "time": "09:00-10:00", "room": "Lab 5"},
            "C2": {"staff": "Mariam Mohamed El-dessouky", "day_ar": "الأحد", "time": "09:30-10:15", "room": "Lab 2"},
            "C3": {"staff": "Doaa Mostafa Ibrahim Darwish", "day_ar": "الاثنين", "time": "13:30-14:30", "room": "Lab 3"},
            "C4": {"staff": "Tuga Ahmed Abd Elhamed Elbillihy", "day_ar": "الأحد", "time": "09:30-10:15", "room": "Lab 5"},
            "D": {"staff": "Mariam Mohamed El-dessouky", "day_ar": "السبت", "time": "11:00-12:00", "room": "Lab 6"},
            "D1": {"staff": "Mariam Ahmed Mohamed Elmorshedy", "day_ar": "الأحد", "time": "14:45-15:30", "room": "Lab 2"},
            "D2": {"staff": "Mariam Mohamed El-dessouky", "day_ar": "السبت", "time": "09:00-09:30", "room": "Lab 6"},
            "D4": {"staff": "Mariam Mohamed El-dessouky", "day_ar": "السبت", "time": "11:00-11:45", "room": "Lab 6"},
            "D5": {"staff": "Mariam Ahmed Mohamed Elmorshedy", "day_ar": "الأحد", "time": "09:30-10:15", "room": "Lab 2"},
        }
    },

    "graphics": {
        "name": "Computer Graphics and Vision",
        "name_ar": "رسوم الحاسب والرؤية",
        "lecture_loc": "Hall 2",
        "lecture_loc_ar": "مدرج 2",
        "lecture_time_ar": "السبت الساعة 11:00 صباحًا",
        "sections": {
            "A": {"staff": "Eman Salah Salem Ahmed", "day_ar": "الأحد", "time": "09:30-10:00", "room": "Graphics Lab"},
            "A4": {"staff": "Salma Khaled Mahmoud Fouda", "day_ar": "السبت", "time": "13:30-14:00", "room": "Lab 7"},
            "A5": {"staff": "Mona Mohamed Abdallah Mohamed", "day_ar": "السبت", "time": "10:15-11:00", "room": "Lab 8"},
            "B2": {"staff": "Nesreen Mohamed Ezz Eldeen", "day_ar": "الاثنين", "time": "13:30-14:00", "room": "Lab 9"},
            "B3": {"staff": "Nesreen Mohamed Ezz Eldeen", "day_ar": "السبت", "time": "09:00-09:30", "room": "Lab 9"},
            "B4": {"staff": "Mona Mohamed Abdallah Mohamed", "day_ar": "الأحد", "time": "09:30-10:15", "room": "Lab 8"},
            "B5": {"staff": "Mona Mohamed Abdallah Mohamed", "day_ar": "السبت", "time": "08:45-09:30", "room": "Lab 8"},
            "C": {"staff": "Eman Salah Salem Ahmed", "day_ar": "الاثنين", "time": "13:00-13:30", "room": "Graphics Lab"},
            "C5": {"staff": "Mona Mohamed Abdallah Mohamed", "day_ar": "السبت", "time": "13:15-14:00", "room": "Lab 8"},
            "D": {"staff": "Eman Salah Salem Ahmed", "day_ar": "الاثنين", "time": "13:00-14:00", "room": "Graphics Lab"},
            "D2": {"staff": "Salma Khaled Mahmoud Fouda", "day_ar": "الأحد", "time": "10:00-10:30", "room": "Lab 7"},
            "D4": {"staff": "Salma Khaled Mahmoud Fouda", "day_ar": "الأحد", "time": "10:00-10:30", "room": "Lab 7"},
            "G1": {"staff": "Nesreen Mohamed Ezz Eldeen", "day_ar": "السبت", "time": "12:00-12:30", "room": "Lab 9"},
        }
    },

    "architecture": {
        "name": "Computer Architecture",
        "name_ar": "معمارية الحاسب",
        "lecture_loc": "Hall 1",
        "lecture_loc_ar": "مدرج 1",
        "lecture_time_ar": "الثلاثاء الساعة 10:00 صباحًا",
        "sections": {
            "A1": {"staff": "Doniya Mohamed Abd-Alhady", "day_ar": "الأحد", "time": "14:45-15:30", "room": "Hardware Lab 1"},
            "A4": {"staff": "Nouran Emad El-Nemr", "day_ar": "الاثنين", "time": "13:30-14:00", "room": "Hardware Lab 2"},
            "A5": {"staff": "Doniya Mohamed Abd-Alhady", "day_ar": "الاثنين", "time": "14:30-15:00", "room": "Hardware Lab 1"},
            "B": {"staff": "Tarek Mohammed Hassan", "day_ar": "الأحد", "time": "09:30-10:00", "room": "Hardware Lab 3"},
            "B1": {"staff": "Menna-Allah Hazem Ahmed Tolba Abo-Elsoud", "day_ar": "الاثنين", "time": "12:00-12:30", "room": "Hardware Lab 4"},
            "B2": {"staff": "Menna-Allah Hazem Ahmed Tolba Abo-Elsoud", "day_ar": "الأحد", "time": "13:00-13:30", "room": "Hardware Lab 4"},
            "B3": {"staff": "Menna-Allah Hazem Ahmed Tolba Abo-Elsoud", "day_ar": "الاثنين", "time": "10:00-10:30", "room": "Hardware Lab 4"},
            "B4": {"staff": "Doniya Mohamed Abd-Alhady", "day_ar": "الاثنين", "time": "09:00-09:30", "room": "Hardware Lab 1"},
            "B5": {"staff": "Menna-Allah Hazem Ahmed Tolba Abo-Elsoud", "day_ar": "الاثنين", "time": "09:30-10:00", "room": "Hardware Lab 4"},
            "C3": {"staff": "Nouran Emad El-Nemr", "day_ar": "الأحد", "time": "10:30-11:00", "room": "Hardware Lab 2"},
            "C4": {"staff": "Doniya Mohamed Abd-Alhady", "day_ar": "الأحد", "time": "15:30-16:15", "room": "Hardware Lab 1"},
            "D": {"staff": "Tarek Mohammed Hassan", "day_ar": "الاثنين", "time": "09:00-09:30", "room": "Hardware Lab 3"},
            "D1": {"staff": "Menna-Allah Hazem Ahmed Tolba Abo-Elsoud", "day_ar": "الأحد", "time": "09:00-09:30", "room": "Hardware Lab 4"},
            "D2": {"staff": "Nouran Emad El-Nemr", "day_ar": "الاثنين", "time": "11:00-11:30", "room": "Hardware Lab 2"},
            "D5": {"staff": "Takwa El Baz El Sayed Elsawy", "day_ar": "الأحد", "time": "09:00-09:30", "room": "Hardware Lab 5"},
        }
    },

    "ai_languages": {
        "name": "Artificial Intelligence Programming Languages",
        "name_ar": "لغات برمجة الذكاء الاصطناعي",
        "lecture_loc": "Hall 4",
        "lecture_loc_ar": "مدرج 4",
        "lecture_time_ar": "الأربعاء الساعة 12:00 ظهرًا",
        "sections": {
            "A": {"staff": "Magdy Zakaria", "day_ar": "السبت", "time": "09:00-09:30", "room": "AI Lab 1"},
            "A2": {"staff": "Aya Mohamed Ibrahim", "day_ar": "السبت", "time": "13:00-13:30", "room": "AI Lab 2"},
            "A3": {"staff": "Aliaa Ghanem Ali Mohamed Baqloul", "day_ar": "السبت", "time": "12:00-12:30", "room": "AI Lab 3"},
            "A4": {"staff": "Aya Mohamed Ibrahim", "day_ar": "الأحد", "time": "11:00-11:45", "room": "AI Lab 2"},
            "B": {"staff": "Magdy Zakaria", "day_ar": "السبت", "time": "09:30-10:00", "room": "AI Lab 1"},
            "B2": {"staff": "Aliaa Ghanem Ali Mohamed Baqloul", "day_ar": "الأحد", "time": "13:00-13:30", "room": "AI Lab 3"},
        }
    },

    "nlp": {
        "name": "Natural Language Processing",
        "name_ar": "معالجة اللغات الطبيعية",
        "lecture_loc": "Hall 5",
        "lecture_loc_ar": "مدرج 5",
        "lecture_time_ar": "الاثنين الساعة 09:00 صباحًا",
        "sections": {
            "A": {"staff": "Samia Mohamed Mohammed Abd-Alhalem", "day_ar": "الأحد", "time": "11:00-11:30", "room": "NLP Lab 1"},
            "A3": {"staff": "Mennatullah Mohamed Fladawy", "day_ar": "الاثنين", "time": "13:15-14:00", "room": "NLP Lab 2"},
            "B1": {"staff": "Manar Sayed Muhammad", "day_ar": "السبت", "time": "09:00-09:30", "room": "NLP Lab 3"},
        }
    },

    "work_based": {
        "name": "Work-based Professional Project",
        "name_ar": "المشروع المهني القائم على العمل",
        "lecture_loc": "Project Room",
        "lecture_loc_ar": "غرفة المشاريع",
        "lecture_time_ar": "الخميس الساعة 02:00 ظهرًا",
        "sections": {
            "A": {"staff": "Moatasem Mohamed El-Saeed Mahmoud Daraz", "day_ar": "الاثنين", "time": "11:00-12:00", "room": "Meeting Room 1"},
        }
    }

}
tags = {
    # مواد الدراسة مع كل المرادفات الممكنة
    "modeling": ["modeling", "modelling", "موديلنج", "المحاكاة", "الموديلينج", "موديلينج"],
    "graphics": ["graphics", "جرافيكس", "الرسوم", "جرافيك", "رسوم الحاسب", "computer graphics"],
    "architecture": ["architecture", "اركتكتشر", "المعمارية", "معمارية", "computer architecture"],
    "ai_languages": ["ai languages", "لغات الذكاء", "ذكاء اصطناعي", "لغات برمجة الذكاء", "ai"],
    "nlp": ["nlp", "اللغات الطبيعية", "نالبي", "معالجة اللغات", "natural language processing"],
    "work_based": ["work based", "المشروع المهني", "مشروع", "البروجكت", "project"],

    # مفاتيح البحث عن "المكان"
    "location_keys": ["فين", "مكان", "أين", "وين", "قاعة", "مدرج", "معمل", "لاب", "lab", "room", "location"],
    
    # مفاتيح البحث عن "الزمان/الموعد"
    "time_keys": ["امتى", "متى", "موعد", "مواعيد", "ساعة", "وقت", "الجدول", "time", "ساعه", "يوم"],
    
    # مفاتيح البحث عن "الأشخاص"
    "staff_keys": ["معيد", "دكتور", "مين بيدي", "مين المعيد", "staff", "doctor", "أستاذ"],
    
    # المعيد خالد
    "khaled": ["خالد", "المعيد خالد", "سكاشن خالد", "مواعيد خالد", "khaled"]
}