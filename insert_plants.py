import sqlite3

# بيانات النباتات (مبنية على تصنيفاتك السابقة)
plants = [
    # الصحراوية
    ("الشيح", "images/sheeh.jpg", "نبتة صحراوية مشهورة", "صحراوية"),
    ("السمر", "images/Samar.jpeg", "شجرة تتحمل الجفاف", "صحراوية"),
    ("الطلح", "images/Talh.jpeg", "نبتة صحراوية شائكة", "صحراوية"),
    ("العُشر", "images/Oshar.jpeg", "نبتة برية ذات أوراق كبيرة", "صحراوية"),
    ("المرخ", "images/Almarak.jpeg", "نبتة صحراوية", "صحراوية"),
    ("السدر (نبق السدر البري)", "images/Seder.jpeg", "شجرة تنمو في البيئات الصحراوية", "صحراوية"),

    # العطرية
    ("الريحان", "images/rayhan.jpg", "نبتة عطرية ذات رائحة زكية", "عطرية"),
    ("الشذاب", "images/shazab.jpg", "نبتة ذات رائحة قوية", "عطرية"),
    ("الكادي", "images/Kadi.jpeg", "نبتة عطرية تُستخدم في الزينة", "عطرية"),
    ("الفل", "images/FOLL.jpeg", "زهرة عطرية جميلة", "عطرية"),
    ("السكب", "images/Sakab.jpeg", "نبتة ذات أوراق عطرية", "عطرية"),

    # العلاجية
    ("السدر", "images/Seder.jpeg", "يستخدم للشعر والعلاج", "علاجية"),
    ("الصبار", "images/sabar.jpg", "يعالج البشرة والشعر", "علاجية"),
    ("حناء", "images/Hena.jpeg", "للتزيين وفوائد علاجية", "علاجية"),

    # الحولية والحبوب
    ("الشعير", "images/Shaaer.jpeg", "من الحبوب الأساسية", "حولية"),
    ("القمح", "images/Qamh1.jpeg", "غذاء رئيسي", "حولية"),
    ("الدخن", "images/Aldken.jpeg", "يُستخدم في المناطق الجافة", "حولية"),
    ("جلجلان", "images/Jalljelan.jpeg", "السمسم", "حولية"),

    # نباتات مناسبة لمناخ المنطقة
    ("المانجا", "images/MANGA.jpeg", "فاكهة استوائية تنمو في المناخ الحار", "مناسبة للمنطقة"),
    ("الجهنمية", "images/JHNAMEAH.jpg", "نبتة زينة تتحمل الحرارة", "مناسبة للمنطقة"),
    ("نعناع", "images/naanaa.jpg", "نبتة ذات استخدامات متعددة", "مناسبة للمنطقة"),

    ("الشعير", "images/Shaaer.jpeg", " من الحبوب الأساسة ", "مناسبة للمنطقة"),
     ("الفل", "images/FOLL.jpeg", "زهرة عطرية جميلة", "مناسبة للمنطقة"),
     ("الصبار", "images/sabar.jpg", "يعالج البشرة والشعر", "مناسبة للمنطقة"),
]

# إنشاء قاعدة البيانات والاتصال
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# إنشاء جدول النباتات
cursor.execute('''
    CREATE TABLE IF NOT EXISTS plants (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        image TEXT,
        description TEXT NOT NULL,
        type TEXT NOT NULL
    )
''')

# مسح أي بيانات سابقة (اختياري)
cursor.execute('DELETE FROM plants')

# إدخال النباتات
cursor.executemany('INSERT INTO plants (name, image, description, type) VALUES (?, ?, ?, ?)', plants)
conn.commit()
conn.close()
print("تم إنشاء قاعدة البيانات وإدخال النباتات بنجاح.")