
import os
import json
import uuid
import traceback

from pathlib import Path
from datetime import date, timedelta
from functools import wraps
from urllib.parse import urlsplit

import cv2
import numpy as np
import tensorflow as tf

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    send_from_directory
)

from werkzeug.utils import secure_filename
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from database import get_db_connection
from disease_info import get_disease_info
from chemical_info import get_chemical_info


# ==================================================
# FLASK CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)

app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "change-this-secret-key-before-deployment"
)

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

UPLOAD_FOLDER = BASE_DIR / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)

app.config["UPLOAD_FOLDER"] = str(UPLOAD_FOLDER)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}
SUPPORTED_LANGUAGES = ["en", "ar"]


# ==================================================
# MODEL CONFIGURATION
# ==================================================

MODEL_PATH = (
    BASE_DIR / "model" / "model" /
    "saved_model" / "flora_model.keras"
)

CLASS_NAMES_PATH = (
    BASE_DIR / "model" / "model" /
    "saved_model" / "class_names.json"
)

print("Loading FloraSense AI model...")

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model not found: {MODEL_PATH}"
    )

if not CLASS_NAMES_PATH.exists():
    raise FileNotFoundError(
        f"Class names file not found: {CLASS_NAMES_PATH}"
    )

model = tf.keras.models.load_model(str(MODEL_PATH))

with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as file:
    class_names = json.load(file)

print("FloraSense AI model loaded successfully.")
print("Number of classes:", len(class_names))

# Predictions below this confidence are rejected as Unknown.
# This is a provisional value and must be calibrated with test images.
CONFIDENCE_THRESHOLD = 70.0


# ==================================================
# TRANSLATIONS
# ==================================================

TRANSLATIONS = {
    "en": {
        "home": "Home",
        "dashboard": "Dashboard",
        "my_plants": "My Plants",
        "login": "Login",
        "register": "Register",
        "logout": "Logout",
        "welcome": "Welcome",

        "invalid_file": "Please upload a JPG, JPEG or PNG image.",
        "file_too_large": "The image is too large. Maximum size is 10 MB.",
        "upload_image": "Please select an image.",
        "invalid_image": "The uploaded file is not a valid image.",
        "image_small": "The image resolution is too small.",
        "image_blurry": "The image is too blurry. Please upload a clearer image.",
        "prediction_error": "Unable to analyze this image. Please try another image.",
        "unknown": "Unknown - FloraSense AI could not identify this image confidently.",

        "login_required": "Please log in to access this page.",
        "invalid_credentials": "Incorrect email or password.",
        "email_exists": "This email is already registered.",
        "registration_success": "Your account has been created successfully.",
        "login_success": "Welcome back!",
        "logout_success": "You have logged out successfully.",

        "password_short": "Password must contain at least 8 characters.",
        "password_mismatch": "Passwords do not match.",
        "required_fields": "Please fill in all required fields.",

        "plant_deleted": "Plant deleted successfully.",
        "plant_watered": "Plant watering information updated.",
        "plant_not_found": "Plant not found.",
        "plant_name_required": "Please enter a plant name.",
        "invalid_watering_interval": "Watering interval must be between 1 and 365 days.",
        "invalid_date": "Please enter a valid date.",
        "plant_added": "Plant added successfully.",

        "server_error": "Something went wrong. Please try again."
    },

    "ar": {
        "home": "الرئيسية",
        "dashboard": "لوحة التحكم",
        "my_plants": "نباتاتي",
        "login": "تسجيل الدخول",
        "register": "إنشاء حساب",
        "logout": "تسجيل الخروج",
        "welcome": "مرحباً",

        "invalid_file": "يرجى رفع صورة بصيغة JPG أو JPEG أو PNG.",
        "file_too_large": "حجم الصورة كبير. الحد الأقصى هو 10 ميغابايت.",
        "upload_image": "يرجى اختيار صورة.",
        "invalid_image": "الملف المرفوع ليس صورة صالحة.",
        "image_small": "دقة الصورة منخفضة جداً.",
        "image_blurry": "الصورة غير واضحة. يرجى رفع صورة أوضح.",
        "prediction_error": "تعذر تحليل الصورة. يرجى تجربة صورة أخرى.",
        "unknown": "غير معروف - لم يتمكن FloraSense AI من تحديد هذه الصورة بدرجة ثقة كافية.",

        "login_required": "يرجى تسجيل الدخول للوصول إلى هذه الصفحة.",
        "invalid_credentials": "البريد الإلكتروني أو كلمة المرور غير صحيحة.",
        "email_exists": "هذا البريد الإلكتروني مسجل بالفعل.",
        "registration_success": "تم إنشاء حسابك بنجاح.",
        "login_success": "مرحباً بعودتك!",
        "logout_success": "تم تسجيل الخروج بنجاح.",

        "password_short": "يجب أن تتكون كلمة المرور من 8 أحرف على الأقل.",
        "password_mismatch": "كلمتا المرور غير متطابقتين.",
        "required_fields": "يرجى ملء جميع الحقول المطلوبة.",

        "plant_deleted": "تم حذف النبات بنجاح.",
        "plant_watered": "تم تحديث معلومات سقي النبات.",
        "plant_not_found": "لم يتم العثور على النبات.",
        "plant_name_required": "يرجى إدخال اسم النبات.",
        "invalid_watering_interval": "يجب أن تكون فترة السقي بين يوم واحد و365 يوماً.",
        "invalid_date": "يرجى إدخال تاريخ صحيح.",
        "plant_added": "تمت إضافة النبات بنجاح.",

        "server_error": "حدث خطأ. يرجى المحاولة مرة أخرى."
    }
}


# ==================================================
# LANGUAGE FUNCTIONS
# ==================================================

def get_language():
    language = session.get("lang", "en")

    if language not in SUPPORTED_LANGUAGES:
        return "en"

    return language


def translate(key):
    language = get_language()

    return TRANSLATIONS.get(
        language,
        TRANSLATIONS["en"]
    ).get(key, key)


@app.context_processor
def inject_global_variables():
    language = get_language()

    return {
        "lang": language,
        "is_rtl": language == "ar",
        "t": translate
    }


# ==================================================
# SET LANGUAGE
# ==================================================

@app.route("/set-language/<lang>")
def set_language(lang):

    if lang not in SUPPORTED_LANGUAGES:
        lang = "en"

    session["lang"] = lang

    referrer = request.referrer

    if referrer:
        parsed_url = urlsplit(referrer)

        # Do not redirect to another website.
        if parsed_url.netloc == request.host:

            # /predict accepts POST only.
            # Redirecting to it with GET causes error 405.
            if parsed_url.path == url_for("predict"):
                return redirect(url_for("home"))

            return redirect(referrer)

    return redirect(url_for("home"))


# ==================================================
# DATABASE HELPER
# ==================================================

def get_connection():
    return get_db_connection()


# ==================================================
# LOGIN REQUIRED
# ==================================================

def login_required(function):

    @wraps(function)
    def decorated_function(*args, **kwargs):

        if "user_id" not in session:

            flash(
                translate("login_required"),
                "warning"
            )

            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return decorated_function


# ==================================================
# IMAGE HELPERS
# ==================================================

def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


def validate_image(image_path):

    image = cv2.imread(str(image_path))

    if image is None:
        return False, "invalid_image"

    height, width = image.shape[:2]

    if width < 100 or height < 100:
        return False, "image_small"

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    sharpness = cv2.Laplacian(
        gray,
        cv2.CV_64F
    ).var()

    if sharpness < 50:
        return False, "image_blurry"

    return True, None


# ==================================================
# PREDICTION FUNCTION
# ==================================================

def predict_plant(image_path):

    image = tf.keras.utils.load_img(
        image_path,
        target_size=(224, 224),
        color_mode="rgb"
    )

    image_array = tf.keras.utils.img_to_array(image)

    image_array = np.expand_dims(
        image_array,
        axis=0
    )

    predictions = model.predict(
        image_array,
        verbose=0
    )[0]

    if len(predictions) != len(class_names):
        raise ValueError(
            "Model output does not match class names."
        )

    if not np.all(np.isfinite(predictions)):
        raise ValueError(
            "Invalid prediction values."
        )

    # Find the class with the highest model score.
    top_index = int(np.argmax(predictions))
    confidence = float(predictions[top_index]) * 100

    # Reject predictions below the configured confidence threshold.
    if confidence < CONFIDENCE_THRESHOLD:
        return "Unknown", round(confidence, 2), []

    # Build the top-three list only for accepted predictions.
    top_indices = np.argsort(predictions)[::-1][:3]

    top_predictions = []

    for index in top_indices:
        top_predictions.append({
            "disease": class_names[index],
            "confidence": round(
                float(predictions[index]) * 100,
                2
            )
        })

    disease = class_names[top_index]

    return disease, round(confidence, 2), top_predictions


# ==================================================
# HOME
# ==================================================

@app.route("/")
def home():
    return render_template("index.html")


# ==================================================
# REGISTER
# ==================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get(
            "full_name", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if not full_name or not email or not password or not confirm_password:

            flash(translate("required_fields"), "danger")
            return redirect(url_for("register"))

        if len(password) < 8:

            flash(translate("password_short"), "danger")
            return redirect(url_for("register"))

        if password != confirm_password:

            flash(translate("password_mismatch"), "danger")
            return redirect(url_for("register"))

        password_hash = generate_password_hash(password)

        connection = None
        cursor = None

        try:

            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT id FROM users WHERE email = %s",
                (email,)
            )

            if cursor.fetchone():

                flash(translate("email_exists"), "danger")
                return redirect(url_for("register"))

            cursor.execute(
                """
                INSERT INTO users
                    (full_name, email, password_hash)
                VALUES (%s, %s, %s)
                """,
                (full_name, email, password_hash)
            )

            connection.commit()

            flash(
                translate("registration_success"),
                "success"
            )

            return redirect(url_for("login"))

        except Exception as error:

            if connection:
                connection.rollback()

            print("Registration error:", repr(error))
            traceback.print_exc()

            flash(translate("server_error"), "danger")

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    return render_template("register.html")


# ==================================================
# LOGIN
# ==================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        connection = None
        cursor = None

        try:

            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT id, full_name, email, password_hash
                FROM users
                WHERE email = %s
                """,
                (email,)
            )

            user = cursor.fetchone()

            if user and check_password_hash(user[3], password):

                # Preserve selected language.
                current_language = get_language()

                session.clear()

                session["lang"] = current_language
                session["user_id"] = user[0]
                session["user_name"] = user[1]
                session["user_email"] = user[2]

                flash(
                    translate("login_success"),
                    "success"
                )

                return redirect(url_for("dashboard"))

            flash(
                translate("invalid_credentials"),
                "danger"
            )

        except Exception as error:

            print("Login error:", repr(error))
            traceback.print_exc()

            flash(translate("server_error"), "danger")

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    return render_template("login.html")


# ==================================================
# LOGOUT
# ==================================================

@app.route("/logout")
def logout():

    current_language = get_language()

    session.clear()

    session["lang"] = current_language

    flash(
        translate("logout_success"),
        "success"
    )

    return redirect(url_for("home"))


# ==================================================
# UPLOADED IMAGES
# ==================================================

@app.route("/uploads/<filename>")
@login_required
def uploaded_file(filename):

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT id
            FROM prediction_history
            WHERE image_filename = %s
              AND user_id = %s
            """,
            (filename, session["user_id"])
        )

        if not cursor.fetchone():
            return "Image not found", 404

        return send_from_directory(
            app.config["UPLOAD_FOLDER"],
            filename
        )

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


# ==================================================
# PREDICT
# ==================================================

@app.route("/predict", methods=["POST"])
@login_required
def predict():

    image_path = None
    prediction_saved = False

    print("\n========== FLORASENSE ANALYSIS ==========")

    try:

        # STEP 1: Check uploaded file.

        if "file" not in request.files:

            print("ERROR: No 'file' field in request.")

            flash(
                translate("upload_image"),
                "warning"
            )

            return redirect(url_for("home"))

        file = request.files["file"]

        if file.filename == "":

            print("ERROR: Empty filename.")

            flash(
                translate("upload_image"),
                "warning"
            )

            return redirect(url_for("home"))

        if not allowed_file(file.filename):

            print("ERROR: Unsupported file extension.")

            flash(
                translate("invalid_file"),
                "danger"
            )

            return redirect(url_for("home"))

        safe_filename = secure_filename(file.filename)

        if "." not in safe_filename:

            print("ERROR: Invalid secure filename.")

            flash(
                translate("invalid_file"),
                "danger"
            )

            return redirect(url_for("home"))

        extension = safe_filename.rsplit(".", 1)[1].lower()

        filename = f"{uuid.uuid4().hex}.{extension}"

        image_path = UPLOAD_FOLDER / filename

        file.save(str(image_path))

        print("STEP 1: Image uploaded successfully.")

        # STEP 2: Validate image.

        valid, error_key = validate_image(image_path)

        print("STEP 2: Image validation:", valid, error_key)

        if not valid:

            image_path.unlink(missing_ok=True)

            flash(
                translate(error_key),
                "warning"
            )

            return redirect(url_for("home"))

        # STEP 3: Predict disease.

        disease, confidence, top_predictions = predict_plant(
            str(image_path)
        )

        print("STEP 3: Prediction completed.")
        print("Disease:", disease)
        print("Confidence:", confidence)

        is_unknown = disease == "Unknown"

        if is_unknown:
            flash(translate("unknown"), "warning")

        # STEP 4: Load disease information.

        language = get_language()

        if is_unknown:
            info = None
            chemical_data = None
        else:
            info = get_disease_info(
                disease,
                language
            )

            chemical_data = get_chemical_info(
                disease,
                language
            )

        print("STEP 4: Disease information loaded.")

        # STEP 5: Save prediction.

        connection = None
        cursor = None

        try:

            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO prediction_history
                    (
                        user_id,
                        image_filename,
                        predicted_disease,
                        confidence
                    )
                VALUES (%s, %s, %s, %s)
                """,
                (
                    session["user_id"],
                    filename,
                    disease,
                    confidence
                )
            )

            connection.commit()
            prediction_saved = True

            print("STEP 5: Prediction saved to database.")

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

        # STEP 6: Display result page.

        print("STEP 6: Rendering result.html.")

        result = render_template(
            "result.html",
            disease=disease,
            confidence=confidence,
            image_filename=filename,
            info=info,
            predictions=top_predictions,
            top_predictions=top_predictions,
            chemical_info=chemical_data,
            is_unknown=is_unknown,
            lang=language
        )

        print("Analysis completed successfully.")
        print("========================================\n")

        return result

    except Exception as error:

        print("\n========== PREDICTION ERROR ==========")
        print("Error:", repr(error))
        traceback.print_exc()
        print("======================================\n")

        # Delete the uploaded image only if its prediction
        # was not successfully saved in the database.
        if (
            image_path
            and image_path.exists()
            and not prediction_saved
        ):
            image_path.unlink(missing_ok=True)

        flash(
            translate("prediction_error"),
            "danger"
        )

        return redirect(url_for("home"))


# ==================================================
# DASHBOARD
# ==================================================

@app.route("/dashboard")
@login_required
def dashboard():

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        user_id = session["user_id"]
        today = date.today()

        cursor.execute(
            "SELECT COUNT(*) FROM plants WHERE user_id = %s",
            (user_id,)
        )

        total_plants = cursor.fetchone()[0]

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM prediction_history
            WHERE user_id = %s
            """,
            (user_id,)
        )

        total_diagnoses = cursor.fetchone()[0]

        cursor.execute(
            """
            SELECT
                id,
                image_filename,
                predicted_disease,
                confidence,
                created_at
            FROM prediction_history
            WHERE user_id = %s
            ORDER BY created_at DESC
            LIMIT 10
            """,
            (user_id,)
        )

        history = cursor.fetchall()

        cursor.execute(
            """
            SELECT
                id,
                plant_name,
                plant_type,
                notes,
                added_at,
                watering_interval,
                last_watered,
                next_watering
            FROM plants
            WHERE user_id = %s
            ORDER BY next_watering ASC NULLS LAST
            """,
            (user_id,)
        )

        plants = cursor.fetchall()

        watering_plants = []

        overdue_count = 0
        due_today_count = 0

        for plant in plants:

            plant_name = plant[1]
            plant_type = plant[2]
            watering_interval = plant[5] or 3
            last_watered = plant[6]
            next_watering = plant[7]

            if next_watering is None:
                continue

            if next_watering < today:
                overdue_count += 1

            elif next_watering == today:
                due_today_count += 1

            watering_plants.append((
                plant_name,
                plant_type,
                watering_interval,
                last_watered,
                next_watering
            ))

        return render_template(
            "dashboard.html",
            total_plants=total_plants,
            total_diagnoses=total_diagnoses,
            overdue_count=overdue_count,
            due_today_count=due_today_count,
            history=history,
            watering_plants=watering_plants,
            today=today
        )

    except Exception as error:

        print("Dashboard error:", repr(error))
        traceback.print_exc()

        flash(
            translate("server_error"),
            "danger"
        )

        return redirect(url_for("home"))

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


# ==================================================
# MY PLANTS
# ==================================================

@app.route("/my-plants", methods=["GET", "POST"])
@login_required
def my_plants():

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        if request.method == "POST":

            plant_name = request.form.get(
                "plant_name", ""
            ).strip()

            plant_type = request.form.get(
                "plant_type", ""
            ).strip()

            notes = request.form.get(
                "notes", ""
            ).strip()

            try:

                watering_interval = int(
                    request.form.get("watering_interval", "3")
                )

            except (TypeError, ValueError):

                watering_interval = 0

            if not plant_name:

                flash(
                    translate("plant_name_required"),
                    "warning"
                )

                return redirect(url_for("my_plants"))

            if not 1 <= watering_interval <= 365:

                flash(
                    translate("invalid_watering_interval"),
                    "warning"
                )

                return redirect(url_for("my_plants"))

            last_watered_text = request.form.get(
                "last_watered", ""
            ).strip()

            if last_watered_text:

                try:

                    last_watered = date.fromisoformat(
                        last_watered_text
                    )

                except ValueError:

                    flash(
                        translate("invalid_date"),
                        "warning"
                    )

                    return redirect(url_for("my_plants"))

            else:

                last_watered = date.today()

            next_watering = last_watered + timedelta(
                days=watering_interval
            )

            cursor.execute(
                """
                INSERT INTO plants
                    (
                        user_id,
                        plant_name,
                        plant_type,
                        notes,
                        watering_interval,
                        last_watered,
                        next_watering
                    )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    session["user_id"],
                    plant_name,
                    plant_type or None,
                    notes or None,
                    watering_interval,
                    last_watered,
                    next_watering
                )
            )

            connection.commit()

            flash(
                translate("plant_added"),
                "success"
            )

            return redirect(url_for("my_plants"))

        cursor.execute(
            """
            SELECT
                id,
                plant_name,
                plant_type,
                notes,
                added_at,
                watering_interval,
                last_watered,
                next_watering
            FROM plants
            WHERE user_id = %s
            ORDER BY added_at DESC
            """,
            (session["user_id"],)
        )

        plants = cursor.fetchall()

        return render_template(
            "my_plants.html",
            plants=plants,
            today=date.today()
        )

    except Exception as error:

        if connection:
            connection.rollback()

        print("My plants error:", repr(error))
        traceback.print_exc()

        flash(
            translate("server_error"),
            "danger"
        )

        return redirect(url_for("dashboard"))

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


# ==================================================
# WATER PLANT
# ==================================================

@app.route("/water-plant/<int:plant_id>", methods=["POST"])
@login_required
def water_plant(plant_id):

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT id
            FROM plants
            WHERE id = %s
              AND user_id = %s
            """,
            (plant_id, session["user_id"])
        )

        if not cursor.fetchone():

            flash(
                translate("plant_not_found"),
                "warning"
            )

            return redirect(url_for("my_plants"))

        cursor.execute(
            """
            UPDATE plants
            SET
                last_watered = CURRENT_DATE,
                next_watering = CURRENT_DATE + watering_interval
            WHERE id = %s
              AND user_id = %s
            """,
            (plant_id, session["user_id"])
        )

        connection.commit()

        flash(
            translate("plant_watered"),
            "success"
        )

    except Exception as error:

        if connection:
            connection.rollback()

        print("Water plant error:", repr(error))
        traceback.print_exc()

        flash(
            translate("server_error"),
            "danger"
        )

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

    return redirect(url_for("my_plants"))


# ==================================================
# DELETE PLANT
# ==================================================

@app.route("/delete-plant/<int:plant_id>", methods=["POST"])
@login_required
def delete_plant(plant_id):

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM plants
            WHERE id = %s
              AND user_id = %s
            """,
            (plant_id, session["user_id"])
        )

        if cursor.rowcount == 0:

            flash(
                translate("plant_not_found"),
                "warning"
            )

        else:

            connection.commit()

            flash(
                translate("plant_deleted"),
                "success"
            )

    except Exception as error:

        if connection:
            connection.rollback()

        print("Delete plant error:", repr(error))
        traceback.print_exc()

        flash(
            translate("server_error"),
            "danger"
        )

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

    return redirect(url_for("my_plants"))


# ==================================================
# ERROR HANDLER
# ==================================================

@app.errorhandler(413)
def file_too_large(error):

    flash(
        translate("file_too_large"),
        "danger"
    )

    return redirect(url_for("home"))


# ==================================================
# RUN APPLICATION
# ==================================================

if __name__ == "__main__":

    app.run(debug=True)
