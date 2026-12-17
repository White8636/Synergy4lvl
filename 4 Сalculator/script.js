// Получаем элементы
const num1 = document.getElementById("num1");
const num2 = document.getElementById("num2");
const result = document.getElementById("result");

// Функция проверки чисел
function parseNumber(value) {
    const normalized = value.trim().replace(",", ".");
    if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(normalized)) return NaN;
    const number = Number(normalized);
    return Number.isFinite(number) ? number : NaN;
}

function getNumbers() {
    const a = parseNumber(num1.value);
    const b = parseNumber(num2.value);
    if (Number.isNaN(a) || Number.isNaN(b)) {
        result.textContent = "Ошибка: введите корректные числа!";
        return null;
    }
    return [a, b];
}

function showResult(value) {
    result.textContent = Number.isFinite(value)
        ? `Результат: ${value}`
        : "Ошибка: результат выходит за допустимый диапазон.";
}

// Функции действий
function add() {
    const nums = getNumbers();
    if (nums) showResult(nums[0] + nums[1]);
}

function subtract() {
    const nums = getNumbers();
    if (nums) showResult(nums[0] - nums[1]);
}

function multiply() {
    const nums = getNumbers();
    if (nums) showResult(nums[0] * nums[1]);
}

function divide() {
    const nums = getNumbers();
    if (nums) {
        if (nums[1] === 0) {
            result.textContent = "Ошибка: деление на ноль!";
        } else {
            showResult(nums[0] / nums[1]);
        }
    }
}

// События на кнопки
document.getElementById("add").addEventListener("click", add);
document.getElementById("subtract").addEventListener("click", subtract);
document.getElementById("multiply").addEventListener("click", multiply);
document.getElementById("divide").addEventListener("click", divide);