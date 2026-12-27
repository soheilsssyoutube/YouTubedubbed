# راهنمای قدم‌به‌قدم: اجرای دوبله فارسی در Google Colab

این راهنما فقط برای کسیه که کدنویسی بلد نیست. فقط کلیک‌ها و کپی‌پیست‌ها رو دنبال کن.

## ۰. یه نکته مهم قبل از شروع
- من (ایجنت) نمی‌تونم مستقیم به Colab تو وصل بشم یا چیزی رو برات اجرا کنم. Colab با حساب Google خودت کار می‌کنه و فقط خودت می‌تونی اجراش کنی.
- ولی کافیه یه لینک باز کنی. نوت‌بوک از GitHub مستقیم توی Colab باز می‌شه.
- اجرای کامل روی GPU (T4) انجام می‌شه و چند دقیقه تا چند ده دقیقه طول می‌کشه.

## ۱. باز کردن نوت‌بوک
این لینک رو توی مرورگر باز کن (با حساب Google خودت وارد شو):

https://colab.research.google.com/github/soheilsssyoutube/YouTubedubbed/blob/arena/f1b57bfa-youtubedubbed/REAL_PERSIAN_DUBBING_COLAB.ipynb

اگه بعد از merge شدن PR روی `main` بودی، این لینک هم کار می‌کنه:
https://colab.research.google.com/github/soheilsssyoutube/YouTubedubbed/blob/main/REAL_PERSIAN_DUBBING_COLAB.ipynb

## ۲. گرفتن GPU
- منوی بالا: **Runtime → Change runtime type**
- Hardware accelerator: **T4 GPU** → Save

## ۳. قبل از اجرا: دسترسی به مدل‌های HuggingFace (یک بار)
pyannote (تشخیص گوینده) مدل «gated» هست. باید یک بار شرایطش رو قبول کنی:
1. وارد https://huggingface.co شو (حساب رایگان بساز).
2. این صفحه رو باز کن و دکمه **Agree / Accept** رو بزن:
   - https://huggingface.co/pyannote/speaker-diarization-community-1
   - اگه در اجرای سلول ۸ خطای `gated` یا `403` دیدی، همون صفحه‌ای که در متن خطا آدرسش هست رو هم قبول کن.
3. یک توکن بساز: huggingface.co → Settings → Access Tokens → **New token** با دسترسی **Write**. توکن رو کپی کن (فقط برای خودت، جایی عمومی نذار).

## ۴. اجرا (یه بار Run all، بدون ریستارت)
1. **Runtime → Disconnect and delete runtime** (یه runtime کاملاً تازه).
2. **Runtime → Change runtime type → T4 GPU** (اگه قبلاً نزدی).
3. **Runtime → Run all**.
4. Colab وسط کار دو بار متوقف می‌شه و منتظرت می‌مونه:
   - **سلول ۴**: توکن HuggingFace رو paste کن و Enter بزن.
   - **سلول ۵**: ویدیوی انگلیسی رو انتخاب کن.
5. بقیه خودکار اجرا می‌شه (چند دقیقه تا چند ده دقیقه).

فقط اگه **سلول ۴** صریحاً گفت «Restart session»، این کار رو بکن: **Runtime → Restart session** و بعد **Run all** رو دوباره بزن. در حالت عادی این پیام نباید بیاد.

## ۵. موقع اجرای سلول‌ها
- **سلول ۴ (تنظیمات)**: کادر توکن ظاهر می‌شه. توکن HuggingFace رو paste کن و Enter بزن (تایپ‌ها مخفی‌ان، طبیعیه).
- **سلول ۵ (آپلود)**: دکمه‌ی Choose Files ظاهر می‌شه. ویدیوی انگلیسی خودت رو انتخاب کن (mp4، mkv، mov). ویدیو چند گوینده داشته باشه بهتره.
- سلول‌های بعدی خودکار اجرا می‌شن. هر سلول که قرمز شد، متن خطا رو کپی کن و برای من بفرست.

## ۶. خروجی
آخر کار، سلول آخر فایل‌های زیر رو دانلود می‌کنه:
- `FINAL_PERSIAN_DUB.mp4` — ویدیوی دوبله‌شده (تصویر اصلی + صدای فارسی + موسیقی/صدای پس‌زمینه)
- `FINAL_QUALITY_REPORT.json` — گزارش فنی

اگه دکمه‌ی دانلود نیومد، از پنل سمت چپ (📁 Files) فایل‌ها رو در پوشه‌ی `/content/persian_dubbing/` پیدا کن.

## ۷. چیزهایی که باید بدونی (صادقانه)
- **تضمین ۱۰۰٪ شباهت صدا و تلفظ کامل فارسی غیرممکنه** با هیچ ابزاری. OmniVoice یک voice cloning «zero-shot» هست: از چند ثانیه صدای انگلیسی هر گوینده تقلید می‌کنه. تُن و رنگ صدا نزدیک میشه، ولی هویت دقیق و احساس تضمین نمی‌شه.
- **تلفظ فارسی**: ترجمه با NLLB انجام می‌شه. اگه کلمه‌ای اشتباه تلفظ شد، باید خروجی رو گوش کنی و موردش رو بگی تا روی آن کار کنیم.
- **کیفیت به ویدیو بستگی داره**: صدای تمیز، بدون همپوشانی زیاد گوینده‌ها، نتیجه‌ی بهتری می‌ده.
- **مجوز مدل‌ها**: NLLB فقط برای استفاده‌ی غیرتجاری است (CC-BY-NC).
- **گوش دادن نهایی با خودته.** گزارش «PASS» فقط یعنی مراحل فنی درست اجرا شدن، نه اینکه کیفیت از نظر انسانی عالیه.

## ۸. اگه خطا دیدی
| خطا | کار |
|---|---|
| `libcudart.so.12` یا `libtorchaudio` | Runtime → Disconnect and delete runtime، بعد از ابتدا از سلول ۱ |
| `Kernel has torch ... loaded in memory` (سلول ۴) | Runtime → Restart session، بعد Run all |
| `Restricted` / `401` / `gated` | مرحله ۳ (قبول شرایط مدل‌ها و توکن Write) رو کامل کن |
| `CUDA GPU is required` | Runtime → Change runtime type → T4 GPU |
| خطای دیگه | متن کامل سلول قرمز رو برای من بفرست |
