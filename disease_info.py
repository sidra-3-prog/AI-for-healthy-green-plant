
def make_info(plant, description_en, description_ar,
              symptoms_en, symptoms_ar,
              treatment_en, treatment_ar,
              prevention_en, prevention_ar,
              status="Disease"):
    return {
        "status": status,
        "plant": {"en": plant, "ar": plant},
        "description": {"en": description_en, "ar": description_ar},
        "symptoms": {"en": symptoms_en, "ar": symptoms_ar},
        "treatment": {"en": treatment_en, "ar": treatment_ar},
        "prevention": {"en": prevention_en, "ar": prevention_ar}
    }


DISEASE_INFO = {

    "Pepper__bell___Bacterial_spot": make_info(
        "Bell Pepper",
        "Bacterial spot is a plant disease caused by bacteria. It can affect leaves and fruits.",
        "التبقع البكتيري مرض نباتي تسببه البكتيريا، ويمكن أن يصيب الأوراق والثمار.",
        "Small dark or water-soaked spots may appear on leaves and fruits.",
        "قد تظهر بقع صغيرة داكنة أو تبدو مبللة بالماء على الأوراق والثمار.",
        "Remove severely affected plant parts when appropriate. Seek local agricultural advice for suitable management.",
        "أزيلي الأجزاء المصابة بشدة عند الحاجة، واستشيري مختصاً زراعياً لمعرفة طريقة المكافحة المناسبة.",
        "Use clean seeds, avoid working with wet plants, and reduce water splashing between plants.",
        "استخدمي بذوراً سليمة، وتجنبي التعامل مع النباتات وهي مبللة، وقللي تناثر الماء بين النباتات."
    ),

    "Pepper__bell___healthy": make_info(
        "Bell Pepper",
        "The pepper leaf appears healthy, with no disease symptoms detected in the image.",
        "تبدو أوراق الفلفل سليمة، ولم تظهر أعراض مرضية في الصورة.",
        "No clear disease symptoms were detected.",
        "لم يتم اكتشاف أعراض مرضية واضحة.",
        "No disease treatment is indicated by this prediction.",
        "لا تشير هذه النتيجة إلى الحاجة لعلاج مرضي.",
        "Continue regular watering, suitable sunlight, and routine plant monitoring.",
        "واصلي الري المناسب، وتوفير ضوء الشمس، ومراقبة النبات بانتظام.",
        "Healthy"
    ),

    "Potato___Early_blight": make_info(
        "Potato",
        "Early blight is a fungal disease that commonly affects older potato leaves.",
        "اللفحة المبكرة مرض فطري يصيب عادة الأوراق القديمة لنبات البطاطا.",
        "Brown spots may develop on leaves, sometimes with concentric rings.",
        "قد تظهر بقع بنية على الأوراق، وأحياناً تكون على شكل حلقات متداخلة.",
        "Remove badly affected leaves when appropriate and consult an agricultural specialist about disease management.",
        "أزيلي الأوراق شديدة الإصابة عند الحاجة، واستشيري مختصاً زراعياً حول المكافحة المناسبة.",
        "Rotate crops, keep plants well spaced, and avoid prolonged leaf wetness.",
        "اتبعي تناوب المحاصيل، واتركي مسافة مناسبة بين النباتات، وتجنبي بقاء الأوراق مبللة لفترات طويلة."
    ),

    "Potato___Late_blight": make_info(
        "Potato",
        "Late blight is a serious disease that can spread quickly in cool and humid conditions.",
        "اللفحة المتأخرة مرض خطير يمكن أن ينتشر بسرعة في الظروف الباردة والرطبة.",
        "Dark, water-soaked areas may appear on leaves and stems.",
        "قد تظهر مناطق داكنة تبدو مبللة بالماء على الأوراق والسيقان.",
        "Seek prompt advice from an agricultural specialist. Confirm the diagnosis before choosing any treatment.",
        "اطلبي نصيحة مختص زراعي بسرعة، وتأكدي من التشخيص قبل اختيار أي علاج.",
        "Use healthy seed potatoes, monitor plants frequently, and avoid excessive leaf moisture.",
        "استخدمي درنات بطاطا سليمة، وراقبي النباتات باستمرار، وتجنبي الرطوبة الزائدة على الأوراق."
    ),

    "Potato___healthy": make_info(
        "Potato",
        "The potato leaf appears healthy, with no disease symptoms detected in the image.",
        "تبدو أوراق البطاطا سليمة، ولم تظهر أعراض مرضية في الصورة.",
        "No clear disease symptoms were detected.",
        "لم يتم اكتشاف أعراض مرضية واضحة.",
        "No disease treatment is indicated by this prediction.",
        "لا تشير هذه النتيجة إلى الحاجة لعلاج مرضي.",
        "Maintain suitable watering, soil care, and regular monitoring.",
        "حافظي على الري المناسب والعناية بالتربة ومراقبة النبات بانتظام.",
        "Healthy"
    ),

    "Tomato_Bacterial_spot": make_info(
        "Tomato",
        "Bacterial spot is a bacterial disease that affects tomato leaves, stems, and fruits.",
        "التبقع البكتيري مرض تسببه البكتيريا ويؤثر في أوراق الطماطم وسيقانها وثمارها.",
        "Small dark spots may appear on leaves and raised or rough spots may develop on fruits.",
        "قد تظهر بقع داكنة صغيرة على الأوراق، وبقع بارزة أو خشنة على الثمار.",
        "Remove affected plant material when appropriate and ask a specialist about suitable control measures.",
        "أزيلي الأجزاء المصابة عند الحاجة، واستشيري مختصاً حول وسائل المكافحة المناسبة.",
        "Use healthy seeds, avoid overhead watering, and keep tools clean.",
        "استخدمي بذوراً سليمة، وتجنبي الري من أعلى النبات، وحافظي على نظافة الأدوات."
    ),

    "Tomato_Early_blight": make_info(
        "Tomato",
        "Early blight is a fungal disease that commonly affects tomato leaves and can reduce plant health.",
        "اللفحة المبكرة مرض فطري يصيب أوراق الطماطم وقد يؤثر في صحة النبات.",
        "Brown leaf spots may appear, often with circular or target-like patterns.",
        "قد تظهر بقع بنية على الأوراق، وغالباً ما تكون دائرية أو تشبه حلقات الهدف.",
        "Remove severely affected leaves when appropriate and seek local advice about disease management.",
        "أزيلي الأوراق شديدة الإصابة عند الحاجة، واطلبي نصيحة محلية حول المكافحة.",
        "Rotate crops, remove plant debris, and provide enough space for air circulation.",
        "اتبعي تناوب المحاصيل، وأزيلي بقايا النباتات، ووفري مساحة كافية لمرور الهواء."
    ),

    "Tomato_Late_blight": make_info(
        "Tomato",
        "Late blight is a serious disease that can spread rapidly, especially in cool and humid weather.",
        "اللفحة المتأخرة مرض خطير يمكن أن ينتشر بسرعة، خاصة في الطقس البارد والرطب.",
        "Dark or water-soaked patches may develop on leaves and stems.",
        "قد تظهر بقع داكنة أو تبدو مبللة بالماء على الأوراق والسيقان.",
        "Seek prompt advice from an agricultural specialist and confirm the diagnosis.",
        "اطلبي نصيحة مختص زراعي بسرعة وتأكدي من التشخيص.",
        "Monitor plants frequently, improve air circulation, and avoid wetting foliage.",
        "راقبي النباتات باستمرار، وحسّني تهوية المحصول، وتجنبي تبليل الأوراق."
    ),

    "Tomato_Leaf_Mold": make_info(
        "Tomato",
        "Tomato leaf mold is a fungal disease often associated with high humidity and poor air circulation.",
        "عفن أوراق الطماطم مرض فطري يرتبط غالباً بالرطوبة العالية وضعف التهوية.",
        "Pale or yellow areas may appear on the upper leaf surface, with mold-like growth underneath.",
        "قد تظهر مناطق شاحبة أو صفراء على سطح الورقة، مع نمو يشبه العفن في الجهة السفلية.",
        "Improve ventilation and remove severely affected leaves when appropriate.",
        "حسّني التهوية وأزيلي الأوراق شديدة الإصابة عند الحاجة.",
        "Avoid excessive humidity, provide good spacing, and water near the soil.",
        "تجنبي الرطوبة الزائدة، واتركي مسافات مناسبة بين النباتات، واسقي قرب التربة."
    ),

    "Tomato_Septoria_leaf_spot": make_info(
        "Tomato",
        "Septoria leaf spot is a fungal disease that mainly affects tomato leaves.",
        "تبقع أوراق السبتوريا مرض فطري يصيب أوراق الطماطم بشكل أساسي.",
        "Small circular spots with pale centers and darker edges may appear on leaves.",
        "قد تظهر بقع دائرية صغيرة ذات مراكز فاتحة وحواف داكنة على الأوراق.",
        "Remove affected lower leaves when appropriate and consult an agricultural specialist.",
        "أزيلي الأوراق السفلية المصابة عند الحاجة واستشيري مختصاً زراعياً.",
        "Rotate crops, remove plant debris, and avoid splashing soil onto leaves.",
        "اتبعي تناوب المحاصيل، وأزيلي بقايا النباتات، وتجنبي تناثر التربة على الأوراق."
    ),

    "Tomato_Spider_mites_Two_spotted_spider_mite": make_info(
        "Tomato",
        "Two-spotted spider mites are tiny pests that feed on plant tissue and may weaken tomato plants.",
        "العنكبوت الأحمر ذو البقعتين آفة صغيرة تتغذى على أنسجة النبات وقد تضعف نبات الطماطم.",
        "Fine pale speckles, leaf discoloration, and delicate webbing may be visible.",
        "قد تظهر نقاط فاتحة دقيقة وتغيرات في لون الأوراق وخيوط عنكبوتية رقيقة.",
        "Confirm the pest identification and ask a specialist about suitable integrated pest management.",
        "تأكدي من تحديد الآفة، واستشيري مختصاً حول المكافحة المتكاملة المناسبة.",
        "Inspect the undersides of leaves, reduce plant stress, and monitor for pest activity.",
        "افحصي الجهة السفلية للأوراق، وقللي إجهاد النبات، وراقبي وجود الآفات."
    ),

    "Tomato__Target_Spot": make_info(
        "Tomato",
        "Target spot is a fungal disease that can affect tomato leaves, stems, and fruits.",
        "تبقع الهدف مرض فطري يمكن أن يصيب أوراق الطماطم وسيقانها وثمارها.",
        "Brown circular lesions may develop, sometimes showing concentric rings.",
        "قد تظهر آفات بنية دائرية، وأحياناً تحتوي على حلقات متداخلة.",
        "Remove badly affected plant material when appropriate and seek specialist advice.",
        "أزيلي الأجزاء شديدة الإصابة عند الحاجة واطلبي نصيحة مختص.",
        "Improve air circulation, avoid prolonged leaf wetness, and remove crop debris.",
        "حسّني التهوية، وتجنبي بقاء الأوراق مبللة، وأزيلي بقايا المحصول."
    ),

    "Tomato__Tomato_YellowLeaf__Curl_Virus": make_info(
        "Tomato",
        "Tomato yellow leaf curl is a viral disease commonly spread by whiteflies.",
        "فيروس تجعد واصفرار أوراق الطماطم مرض فيروسي ينتقل غالباً بواسطة الذبابة البيضاء.",
        "Leaves may become yellow, curl upward, and show reduced growth.",
        "قد تصفر الأوراق وتتجعد إلى الأعلى، وقد يتباطأ نمو النبات.",
        "There is no direct cure for an infected plant. Seek local advice about managing infected plants and the insect vector.",
        "لا يوجد علاج مباشر للنبات المصاب. استشيري مختصاً حول التعامل مع النباتات المصابة والناقل الحشري.",
        "Use healthy seedlings, monitor for whiteflies, and remove infected plants when advised.",
        "استخدمي شتلات سليمة، وراقبي الذبابة البيضاء، وأزيلي النباتات المصابة عند توصية المختص."
    ),

    "Tomato__Tomato_mosaic_virus": make_info(
        "Tomato",
        "Tomato mosaic virus is a viral disease that can affect leaves, growth, and fruit quality.",
        "فيروس موزاييك الطماطم مرض فيروسي يمكن أن يؤثر في الأوراق والنمو وجودة الثمار.",
        "Leaves may show light and dark green mosaic patterns, distortion, or reduced growth.",
        "قد تظهر على الأوراق أنماط فسيفسائية خضراء فاتحة وداكنة أو تشوهات أو ضعف في النمو.",
        "There is no direct cure for viral infection. Confirm the diagnosis and seek agricultural advice.",
        "لا يوجد علاج مباشر للعدوى الفيروسية. تأكدي من التشخيص واطلبي نصيحة زراعية.",
        "Use clean tools and healthy seeds, and avoid handling plants with contaminated hands.",
        "استخدمي أدوات نظيفة وبذوراً سليمة، وتجنبي لمس النباتات بأيدٍ ملوثة."
    ),

    "Tomato_healthy": make_info(
        "Tomato",
        "The tomato leaf appears healthy, with no disease symptoms detected in the image.",
        "تبدو أوراق الطماطم سليمة، ولم تظهر أعراض مرضية في الصورة.",
        "No clear disease symptoms were detected.",
        "لم يتم اكتشاف أعراض مرضية واضحة.",
        "No disease treatment is indicated by this prediction.",
        "لا تشير هذه النتيجة إلى الحاجة لعلاج مرضي.",
        "Maintain suitable watering, good air circulation, and regular monitoring.",
        "حافظي على الري المناسب والتهوية الجيدة ومراقبة النبات بانتظام.",
        "Healthy"
    )
}


DEFAULT_INFO = make_info(
    "Unknown plant",
    "The system could not find detailed information for this prediction.",
    "لم يتمكن النظام من العثور على معلومات تفصيلية لهذه النتيجة.",
    "The symptoms could not be identified reliably.",
    "تعذر تحديد الأعراض بشكل موثوق.",
    "Take another clear photo and consider asking an agricultural specialist.",
    "التقطي صورة واضحة أخرى، ويمكنك استشارة مختص زراعي.",
    "Continue monitoring the plant and use healthy growing practices.",
    "واصلي مراقبة النبات واتبعي ممارسات زراعية سليمة.",
    "Unknown"
)


def get_disease_info(disease, lang="en"):
    """Return disease information in the selected language."""

    info = DISEASE_INFO.get(disease, DEFAULT_INFO)

    language = "ar" if lang == "ar" else "en"

    return {
        key: value.get(language, value.get("en", ""))
        if isinstance(value, dict)
        else value
        for key, value in info.items()
    }