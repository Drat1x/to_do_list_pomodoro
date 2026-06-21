/*
 * تایمر پومودورو (سمت کاربر / مرورگر).
 *
 * تکنیک پومودورو: مدتی متمرکز کار می‌کنی (مثلاً ۲۵ دقیقه)،
 * بعد کمی استراحت می‌کنی. این فایل همین چرخه را پیاده می‌کند.
 *
 * نکته: این تایمر کاملاً در مرورگر اجرا می‌شود و به سرور (جنگو) کاری ندارد؛
 * برای همین سریع و ساده است.
 */

// ====== ۱) گرفتن عناصر صفحه (DOM) ======
const timerDisplay = document.getElementById("timer");      // متن نمایش زمان
const startBtn = document.getElementById("start-btn");
const pauseBtn = document.getElementById("pause-btn");
const resetBtn = document.getElementById("reset-btn");
const roundCountEl = document.getElementById("round-count"); // شمارنده‌ی دوره‌ها
const modeButtons = document.querySelectorAll(".mode-btn");  // دکمه‌های حالت

// ====== ۲) متغیّرهای وضعیت تایمر ======
let totalSeconds = 25 * 60;   // زمان فعلی بر حسب ثانیه (پیش‌فرض: ۲۵ دقیقه)
let remaining = totalSeconds; // ثانیه‌های باقی‌مانده
let timerId = null;           // شناسه‌ی setInterval؛ null یعنی تایمر خاموش است
let currentMode = "work";     // حالت فعلی: work / short / long

// تعداد دوره‌های کامل‌شده را از حافظه‌ی مرورگر می‌خوانیم (تا با رفرش پاک نشود).
let rounds = Number(localStorage.getItem("pomodoroRounds") || 0);


// ====== ۳) توابع کمکی ======

// عددهای انگلیسی را به فارسی تبدیل می‌کند (۰۱۲۳...).
function toPersian(text) {
    const map = ["۰", "۱", "۲", "۳", "۴", "۵", "۶", "۷", "۸", "۹"];
    return String(text).replace(/[0-9]/g, (d) => map[d]);
}

// ثانیه‌ها را به شکل «دقیقه:ثانیه» روی صفحه نشان می‌دهد. مثال: 04:09
function updateDisplay() {
    const minutes = Math.floor(remaining / 60);
    const seconds = remaining % 60;
    // padStart(2, "0") یعنی همیشه دو رقمی باشد (مثلاً 09 به‌جای 9).
    const text =
        String(minutes).padStart(2, "0") + ":" + String(seconds).padStart(2, "0");
    timerDisplay.textContent = toPersian(text);
    // عنوان تب مرورگر را هم به‌روز می‌کنیم.
    document.title = toPersian(text) + " — پومودورو";
}

// شمارنده‌ی دوره‌ها را نمایش و در حافظه ذخیره می‌کند.
function updateRounds() {
    roundCountEl.textContent = toPersian(rounds);
    localStorage.setItem("pomodoroRounds", rounds);
}


// ====== ۴) منطق اصلی تایمر ======

// با هر بار صدا زدن، هر یک ثانیه «remaining» را یکی کم می‌کند (tick).
function tick() {
    if (remaining > 0) {
        remaining -= 1;
        updateDisplay();
    } else {
        // زمان تمام شد!
        stopTimer();
        // اگر حالت «تمرکز» بود، یک دوره‌ی کامل به شمارنده اضافه کن.
        if (currentMode === "work") {
            rounds += 1;
            updateRounds();
        }
        alert("زمان تمام شد! ⏰");
    }
}

// تایمر را شروع می‌کند.
function startTimer() {
    if (timerId !== null) return;             // اگر در حال اجراست، کاری نکن
    timerId = setInterval(tick, 1000);        // هر ۱۰۰۰ میلی‌ثانیه = ۱ ثانیه
}

// تایمر را متوقف می‌کند (بدون ریست کردن زمان).
function stopTimer() {
    clearInterval(timerId);
    timerId = null;
}

// تایمر را به مقدار اولیه‌ی همین حالت برمی‌گرداند.
function resetTimer() {
    stopTimer();
    remaining = totalSeconds;
    updateDisplay();
}

// حالت را عوض می‌کند (تمرکز / استراحت کوتاه / استراحت بلند).
function setMode(button) {
    stopTimer();
    currentMode = button.dataset.mode;                 // مقدار data-mode
    totalSeconds = Number(button.dataset.minutes) * 60; // data-minutes × ۶۰
    remaining = totalSeconds;
    updateDisplay();

    // ظاهر دکمه‌ی فعال را مشخص می‌کنیم.
    modeButtons.forEach((b) => b.classList.remove("active"));
    button.classList.add("active");
}


// ====== ۵) اتصال دکمه‌ها به توابع (Event Listeners) ======
startBtn.addEventListener("click", startTimer);
pauseBtn.addEventListener("click", stopTimer);
resetBtn.addEventListener("click", resetTimer);
modeButtons.forEach((button) => {
    button.addEventListener("click", () => setMode(button));
});


// ====== ۶) نمایش اولیه هنگام باز شدن صفحه ======
updateDisplay();
updateRounds();
