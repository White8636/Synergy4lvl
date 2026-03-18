// Получаем элементы
const num1 = document.getElementById("num1");
const num2 = document.getElementById("num2");
const result = document.getElementById("result");

// Функция проверки чисел
function getNumbers() {
    const a = parseFloat(num1.value);
    const b = parseFloat(num2.value);
    if (isNaN(a) || isNaN(b)) {
        result.textContent = "Ошибка: введите корректные числа!";
        return null;
    }
    return [a, b];
}

// Функции действий
function add() {
    const nums = getNumbers();
    if (nums) result.textContent = `Результат: ${nums[0] + nums[1]}`;
}

function subtract() {
    const nums = getNumbers();
    if (nums) result.textContent = `Результат: ${nums[0] - nums[1]}`;
}

function multiply() {
    const nums = getNumbers();
    if (nums) result.textContent = `Результат: ${nums[0] * nums[1]}`;
}

function divide() {
    const nums = getNumbers();
    if (nums) {
        if (nums[1] === 0) {
            result.textContent = "Ата-та, деление на ноль!";
        } else {
            result.textContent = `Результат: ${nums[0] / nums[1]}`;
        }
    }
}

// События на кнопки
document.getElementById("add").addEventListener("click", add);
document.getElementById("subtract").addEventListener("click", subtract);
document.getElementById("multiply").addEventListener("click", multiply);
document.getElementById("divide").addEventListener("click", divide);