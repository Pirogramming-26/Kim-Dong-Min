let answer = [];
let attempts = 9;

function generate_numbers() {
    answer = [];

    while (answer.length < 3) {

        let num = Math.floor(Math.random() * 10);

        if (!answer.includes(num)) {
            answer.push(num);
        }
    }
}

function check_numbers() {
    let num1 = document.getElementById("number1").value;
    let num2 = document.getElementById("number2").value;
    let num3 = document.getElementById("number3").value;

    if (num1 === "" || num2 === "" || num3 === "") {
        delete_inputs();
        return;
    }

    if (isNaN(num1) || isNaN(num2) || isNaN(num3) ||
        num1.trim() === "" || num2.trim() === "" || num3.trim() === "") {
        delete_inputs();
        return;
    }

    if (num1 === num2 || num1 === num3 || num2 === num3) {
        delete_inputs();
        return;
    }

    let user_answer = [Number(num1), Number(num2), Number(num3)];

    let strike = 0;
    let ball = 0;
    let result;

    for (let i = 0; i < 3; i++) {
        if (user_answer[i] === answer[i]) {
            strike++;
        } else if (answer.includes(user_answer[i])) {
            ball++;
        }
    }

    const results = document.getElementById("results");
    if (strike === 0 && ball === 0) {
        result = `<span class="num-result out">O</span>`;
    }
    
    else {
    result = `
        ${strike}<span class="num-result strike">S</span>
        ${ball}<span class="num-result ball">B</span>`;
    }

    results.style.width = "100%";

    results.innerHTML += `
        <div class="check-result">
            <span class="left" style="flex: 1; text-align: left;">
                ${user_answer.join(" ")}
            </span>

            <span>
            :
            </span>

            <span class="right" style="flex: 1; text-align: right;">
            ${result}
            </span>
        </div>`;

    attempts--;
    document.getElementById("attempts").textContent = attempts;

    const game_result_img = document.getElementById("game-result-img");
    const submit_button = document.querySelector(".submit-button");

    if (strike === 3) {
        game_result_img.src = "./success.png";
        submit_button.disabled = true;
    }

    else if (attempts === 0) {
    game_result_img.src = "./fail.png";
    submit_button.disabled = true;
    }

    delete_inputs();
}

function delete_inputs() {
    document.getElementById("number1").value = "";
    document.getElementById("number2").value = "";
    document.getElementById("number3").value = "";

    document.getElementById("number1").focus();
}

function init_game() {
    attempts = 9;

    generate_numbers();
    delete_inputs();

    document.getElementById("attempts").textContent = attempts;
    document.getElementById("results").innerHTML = "";
    document.getElementById("game-result-img").removeAttribute("src");
    document.querySelector(".submit-button").disabled = false;
}

init_game();