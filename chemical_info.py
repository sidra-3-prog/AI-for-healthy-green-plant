
def make_product(ingredient_en, ingredient_ar,
                 category_en, category_ar,
                 purpose_en, purpose_ar,
                 note_en="", note_ar=""):
    return {
        "active_ingredient": {
            "en": ingredient_en,
            "ar": ingredient_ar
        },
        "category": {
            "en": category_en,
            "ar": category_ar
        },
        "purpose": {
            "en": purpose_en,
            "ar": purpose_ar
        },
        "note": {
            "en": note_en,
            "ar": note_ar
        }
    }


def make_chemical(disease_type_en, disease_type_ar,
                  products=None,
                  warning_en="",
                  warning_ar="",
                  vector_control=None):
    return {
        "type": {
            "en": disease_type_en,
            "ar": disease_type_ar
        },
        "products": products or [],
        "warning": {
            "en": warning_en,
            "ar": warning_ar
        },
        "vector_control": vector_control
    }


BACTERIAL_WARNING_EN = (
    "Chemical control is not a guaranteed cure. Confirm the diagnosis, "
    "check that any product is registered for this crop in Algeria, "
    "and follow its official label. Consult an agricultural specialist."
)

BACTERIAL_WARNING_AR = (
    "المكافحة الكيميائية ليست علاجاً مضموناً. تأكدي من التشخيص، "
    "ومن تسجيل أي منتج لهذا المحصول في الجزائر، "
    "واتبعي تعليمات الملصق الرسمي واستشيري مختصاً زراعياً."
)

FUNGAL_WARNING_EN = (
    "Management depends on the disease and its severity. Any fungicide "
    "must be approved for the crop and disease in Algeria. Follow the "
    "product label and consult an agricultural specialist."
)

FUNGAL_WARNING_AR = (
    "تعتمد المكافحة على نوع المرض وشدته. يجب أن يكون أي مبيد فطري "
    "معتمداً للمحصول والمرض في الجزائر. اتبعي تعليمات المنتج "
    "واستشيري مختصاً زراعياً."
)

VIRUS_WARNING_EN = (
    "There is no chemical product that cures a virus-infected plant. "
    "Management focuses on prevention, hygiene, monitoring, and "
    "controlling the insect vector when appropriate."
)

VIRUS_WARNING_AR = (
    "لا يوجد منتج كيميائي يعالج النبات المصاب بالفيروس. "
    "تركز المكافحة على الوقاية والنظافة والمراقبة "
    "والتعامل مع الحشرة الناقلة عند الحاجة."
)

PEST_WARNING_EN = (
    "Correct pest identification is important. Ask an agricultural "
    "specialist about integrated pest management and locally approved "
    "products. Follow the official label."
)

PEST_WARNING_AR = (
    "من المهم تحديد الآفة بشكل صحيح. استشيري مختصاً زراعياً حول "
    "المكافحة المتكاملة والمنتجات المعتمدة محلياً، "
    "واتبعي تعليمات الملصق الرسمي."
)

HEALTHY_WARNING_EN = (
    "The image was classified as healthy. No chemical treatment is "
    "indicated by this prediction. Continue monitoring the plant."
)

HEALTHY_WARNING_AR = (
    "تم تصنيف الصورة على أنها سليمة. لا تشير هذه النتيجة إلى الحاجة "
    "إلى علاج كيميائي. واصلي مراقبة النبات."
)


CHEMICAL_INFO = {

    "Pepper__bell___Bacterial_spot": make_chemical(
        "Bacterial disease",
        "مرض بكتيري",
        products=[
            make_product(
                "Copper-based compounds",
                "مركبات أساسها النحاس",
                "Protective bactericide",
                "مبيد بكتيري وقائي",
                "May help reduce bacterial spread when an approved product is used correctly.",
                "قد تساعد في الحد من انتشار البكتيريا عند استخدام منتج معتمد وفق تعليماته.",
                "Preventive management is generally more useful than attempting to treat severe infection.",
                "تكون الإجراءات الوقائية عادة أكثر فائدة من محاولة معالجة الإصابة الشديدة."
            )
        ],
        warning_en=BACTERIAL_WARNING_EN,
        warning_ar=BACTERIAL_WARNING_AR
    ),

    "Pepper__bell___healthy": make_chemical(
        "Healthy plant",
        "نبات سليم",
        warning_en=HEALTHY_WARNING_EN,
        warning_ar=HEALTHY_WARNING_AR
    ),

    "Potato___Early_blight": make_chemical(
        "Fungal disease",
        "مرض فطري",
        products=[
            make_product(
                "Registered fungicide active ingredients",
                "مواد فعالة لمبيدات فطرية معتمدة",
                "Fungicide",
                "مبيد فطري",
                "Some approved fungicides may help manage early blight as part of an integrated disease-management plan.",
                "قد تساعد بعض المبيدات الفطرية المعتمدة في مكافحة اللفحة المبكرة ضمن خطة متكاملة لإدارة المرض.",
                "The suitable product depends on local registration, crop stage, and diagnosis.",
                "يعتمد اختيار المنتج المناسب على التسجيل المحلي ومرحلة نمو المحصول والتشخيص."
            )
        ],
        warning_en=FUNGAL_WARNING_EN,
        warning_ar=FUNGAL_WARNING_AR
    ),

    "Potato___Late_blight": make_chemical(
        "Fungal-like disease caused by an oomycete",
        "مرض شبيه بالفطريات تسببه كائنات البيضيات",
        products=[
            make_product(
                "Approved late-blight fungicide active ingredients",
                "مواد فعالة معتمدة لمكافحة اللفحة المتأخرة",
                "Disease-management product",
                "منتج لإدارة المرض",
                "Locally approved products may be part of a specialist-guided late-blight management plan.",
                "قد تكون المنتجات المعتمدة محلياً جزءاً من خطة مكافحة اللفحة المتأخرة بإشراف مختص.",
                "Late blight can spread quickly. Obtain prompt agricultural advice.",
                "يمكن أن تنتشر اللفحة المتأخرة بسرعة. اطلبي نصيحة زراعية دون تأخير."
            )
        ],
        warning_en=FUNGAL_WARNING_EN,
        warning_ar=FUNGAL_WARNING_AR
    ),

    "Potato___healthy": make_chemical(
        "Healthy plant",
        "نبات سليم",
        warning_en=HEALTHY_WARNING_EN,
        warning_ar=HEALTHY_WARNING_AR
    ),

    "Tomato_Bacterial_spot": make_chemical(
        "Bacterial disease",
        "مرض بكتيري",
        products=[
            make_product(
                "Copper-based compounds",
                "مركبات أساسها النحاس",
                "Protective bactericide",
                "مبيد بكتيري وقائي",
                "May help reduce bacterial spread when an approved product is used correctly.",
                "قد تساعد في الحد من انتشار البكتيريا عند استخدام منتج معتمد وفق تعليماته.",
                "These products do not guarantee recovery of already damaged plant tissue.",
                "لا تضمن هذه المنتجات تعافي الأنسجة النباتية المتضررة بالفعل."
            )
        ],
        warning_en=BACTERIAL_WARNING_EN,
        warning_ar=BACTERIAL_WARNING_AR
    ),

    "Tomato_Early_blight": make_chemical(
        "Fungal disease",
        "مرض فطري",
        products=[
            make_product(
                "Registered fungicide active ingredients",
                "مواد فعالة لمبيدات فطرية معتمدة",
                "Fungicide",
                "مبيد فطري",
                "Some approved fungicides may help manage early blight as part of an integrated disease-management plan.",
                "قد تساعد بعض المبيدات الفطرية المعتمدة في مكافحة اللفحة المبكرة ضمن خطة متكاملة لإدارة المرض."
            )
        ],
        warning_en=FUNGAL_WARNING_EN,
        warning_ar=FUNGAL_WARNING_AR
    ),

    "Tomato_Late_blight": make_chemical(
        "Fungal-like disease caused by an oomycete",
        "مرض شبيه بالفطريات تسببه كائنات البيضيات",
        products=[
            make_product(
                "Approved late-blight fungicide active ingredients",
                "مواد فعالة معتمدة لمكافحة اللفحة المتأخرة",
                "Disease-management product",
                "منتج لإدارة المرض",
                "Locally approved products may be part of a specialist-guided late-blight management plan.",
                "قد تكون المنتجات المعتمدة محلياً جزءاً من خطة مكافحة اللفحة المتأخرة بإشراف مختص."
            )
        ],
        warning_en=FUNGAL_WARNING_EN,
        warning_ar=FUNGAL_WARNING_AR
    ),

    "Tomato_Leaf_Mold": make_chemical(
        "Fungal disease",
        "مرض فطري",
        products=[
            make_product(
                "Registered fungicide active ingredients",
                "مواد فعالة لمبيدات فطرية معتمدة",
                "Fungicide",
                "مبيد فطري",
                "A specialist can determine whether an approved fungicide is appropriate.",
                "يمكن للمختص تحديد ما إذا كان استخدام مبيد فطري معتمد مناسباً.",
                "Improving ventilation and reducing humidity are also important.",
                "تحسين التهوية وتقليل الرطوبة من الإجراءات المهمة أيضاً."
            )
        ],
        warning_en=FUNGAL_WARNING_EN,
        warning_ar=FUNGAL_WARNING_AR
    ),

    "Tomato_Septoria_leaf_spot": make_chemical(
        "Fungal disease",
        "مرض فطري",
        products=[
            make_product(
                "Registered fungicide active ingredients",
                "مواد فعالة لمبيدات فطرية معتمدة",
                "Fungicide",
                "مبيد فطري",
                "Some approved fungicides may be considered as part of an integrated management plan.",
                "يمكن النظر في بعض المبيدات الفطرية المعتمدة ضمن خطة مكافحة متكاملة."
            )
        ],
        warning_en=FUNGAL_WARNING_EN,
        warning_ar=FUNGAL_WARNING_AR
    ),

    "Tomato_Spider_mites_Two_spotted_spider_mite": make_chemical(
        "Pest infestation",
        "إصابة بآفة حشرية دقيقة",
        products=[
            make_product(
                "Approved miticide active ingredients",
                "مواد فعالة معتمدة لمكافحة الأكاروس",
                "Miticide / Acaricide",
                "مبيد أكاروسي",
                "A locally approved miticide may be considered after confirming the pest identification.",
                "يمكن النظر في مبيد أكاروسي معتمد محلياً بعد التأكد من تحديد الآفة.",
                "Integrated pest management and regular monitoring are important.",
                "تعد المكافحة المتكاملة والمراقبة المنتظمة من الأمور المهمة."
            )
        ],
        warning_en=PEST_WARNING_EN,
        warning_ar=PEST_WARNING_AR
    ),

    "Tomato__Target_Spot": make_chemical(
        "Fungal disease",
        "مرض فطري",
        products=[
            make_product(
                "Registered fungicide active ingredients",
                "مواد فعالة لمبيدات فطرية معتمدة",
                "Fungicide",
                "مبيد فطري",
                "A specialist can determine whether a registered fungicide is suitable for this disease and crop.",
                "يمكن للمختص تحديد ما إذا كان المبيد الفطري المسجل مناسباً لهذا المرض والمحصول."
            )
        ],
        warning_en=FUNGAL_WARNING_EN,
        warning_ar=FUNGAL_WARNING_AR
    ),

    "Tomato__Tomato_YellowLeaf__Curl_Virus": make_chemical(
        "Viral disease",
        "مرض فيروسي",
        products=[],
        warning_en=VIRUS_WARNING_EN,
        warning_ar=VIRUS_WARNING_AR,
        vector_control=make_product(
            "Whitefly management methods",
            "وسائل مكافحة الذبابة البيضاء",
            "Vector management",
            "مكافحة الحشرة الناقلة",
            "Whitefly monitoring and locally approved control measures may help reduce the spread of the virus.",
            "قد تساعد مراقبة الذبابة البيضاء ووسائل المكافحة المعتمدة محلياً في الحد من انتشار الفيروس.",
            "Controlling whiteflies does not cure plants that are already infected.",
            "مكافحة الذبابة البيضاء لا تعالج النباتات المصابة بالفعل."
        )
    ),

    "Tomato__Tomato_mosaic_virus": make_chemical(
        "Viral disease",
        "مرض فيروسي",
        products=[],
        warning_en=VIRUS_WARNING_EN,
        warning_ar=VIRUS_WARNING_AR
    ),

    "Tomato_healthy": make_chemical(
        "Healthy plant",
        "نبات سليم",
        warning_en=HEALTHY_WARNING_EN,
        warning_ar=HEALTHY_WARNING_AR
    )
}


DEFAULT_CHEMICAL_INFO = make_chemical(
    "Unknown disease",
    "مرض غير محدد",
    products=[],
    warning_en=(
        "The disease could not be identified reliably. Do not choose a "
        "chemical product based only on this prediction. Obtain expert advice."
    ),
    warning_ar=(
        "تعذر تحديد المرض بشكل موثوق. لا تختاري أي منتج كيميائي اعتماداً "
        "على هذه النتيجة فقط. اطلبي نصيحة مختص."
    )
)


def get_chemical_info(disease, lang="en"):
    """Return chemical information in the selected language."""
    info = CHEMICAL_INFO.get(disease, DEFAULT_CHEMICAL_INFO)
    language = "ar" if lang == "ar" else "en"

    result = {
        "type": info["type"].get(language, info["type"]["en"]),
        "warning": info["warning"].get(language, info["warning"]["en"]),
        "products": []
    }

    for product in info.get("products", []):
        result["products"].append({
            key: value.get(language, value.get("en", ""))
            if isinstance(value, dict) else value
            for key, value in product.items()
        })

    vector = info.get("vector_control")

    if vector:
        result["vector_control"] = {
            key: value.get(language, value.get("en", ""))
            if isinstance(value, dict) else value
            for key, value in vector.items()
        }

    return result
