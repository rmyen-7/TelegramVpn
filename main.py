import telebot
import time
import logging

# إعداد logging لرؤية الأخطاء
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# 1. استبدل 'YOUR_BOT_TOKEN' برمز البوت الخاص بك (يفضل إخفاؤه في ملف .env)
# ⚠️ ملاحظة: قمت بتغيير الرمز المذكور في الكود حفاظاً على أمانك
BOT_TOKEN = "8499232871:AAF31fyi5DFHkmRv6gGvRVdWiet_f0_c9Ko" # الرمز الخاص بك هنا
bot = telebot.TeleBot(BOT_TOKEN)

# قراءة معرف القناة من الملف
try:
    with open('قناة.txt', 'r', encoding='utf-8') as file:
        TARGET_CHANNEL_ID = file.read().strip() # استخدام .strip() لإزالة المسافات والسطور الجديدة
        # تحويل المعرف إلى سلسلة نصية مع إشارة @ إذا كان username أو -100 إذا كان channel ID رقمي
        # إذا كنت تستخدم معرف رقمي، تأكد من إضافة -100 في البداية
        logging.info(f"معرف القناة المستهدف: {TARGET_CHANNEL_ID}")
except FileNotFoundError:
    logging.error("ملف قناة.txt غير موجود. يرجى إنشاءه ووضع معرف القناة فيه.")
    TARGET_CHANNEL_ID = None
except Exception as e:
    logging.error(f"خطأ في قراءة ملف القناة: {e}")
    TARGET_CHANNEL_ID = None

# ----------------- الدوال -----------------

def is_user_member(user_id, channel_id):
    """التحقق من عضوية المستخدم في القناة."""
    if not channel_id:
        return False
    try:
        # استخدام دالة get_chat_member
        member = bot.get_chat_member(chat_id=channel_id, user_id=user_id)
        
        # نعتبر المستخدم عضواً إذا كانت حالته: member, creator, أو administrator
        # 'left' و 'kicked' تعني أنه ليس عضواً
        return member.status not in ['left', 'kicked']
    except Exception as e:
        # التعامل مع الأخطاء (مثل عدم وجود البوت كإداري في القناة)
        logging.error(f"خطأ أثناء فحص العضوية في القناة {channel_id}: {e}")
        return False

@bot.message_handler(commands=['start'])
def handle_start(message):
    """معالج أمر /start."""
    user_id = message.from_user.id
    first_name = message.from_user.first_name or "صديقي"
    
    if not TARGET_CHANNEL_ID:
         response = "عفواً، لا يمكنني التحقق من العضوية. يرجى التواصل مع المسؤول."
         bot.send_message(message.chat.id, response)
         return

    if is_user_member(user_id, TARGET_CHANNEL_ID):
        # المستخدم عضو في القناة
        with open('محتوى.txt', 'r', encoding='utf-8') as file:
            response = file.read().strip()
            response = str(response)
            response = response.replace("##first_name", first_name)
        
    else:
        # المستخدم ليس عضواً
        # ملاحظة: تأكد من أن TARGET_CHANNEL_ID يحتوي على رابط قابل للنقر أو معرف البوت
        # لتوجيه المستخدم إلى القناة.
        response = (
            f"السلام عليكم يا {first_name} ❤️!\n"
            f"أنت لست مشتركاً معنا بالقناة. 🔔\n"
            f"إنضم للقناة ثم أرسل \n"
            f"**`/start`**\n"
            f"لإستلام حسابك مجاناً. ⚡️✅ \n"
            f"**{TARGET_CHANNEL_ID}** انضم إلينا من الأولين." # يفضل وضع رابط القناة هنا
        )
        
        ena = f"{first_name}\n عمل البوت للمرة لولة 💎."
        bot.send_message("8465974996", ena, parse_mode='Markdown')
        
    bot.send_message(message.chat.id, response, parse_mode='Markdown')

# ----------------- التشغيل -----------------

if __name__ == '__main__':
    # ⚠️ قمنا بإزالة كود Flask واستبدالنا التشغيل بـ Polling
    logging.info("بدء تشغيل البوت باستخدام Polling...")
    
    while True:
        try:
            # يبدأ البوت في الاستماع للرسائل الواردة بشكل متكرر
            bot.polling(none_stop=True, interval=0)
        except Exception as e:
            # التعامل مع أي خطأ قد يؤدي إلى توقف البوت ومحاولة إعادة التشغيل
            logging.error(f"خطأ في الاتصال: {e}. محاولة إعادة التشغيل بعد 5 ثوانٍ...")
            time.sleep(5)