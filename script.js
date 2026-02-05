let input = document.getElementById("taskInput");
let btn = document.getElementById("addBtn");
let list = document.getElementById("list");

btn.addEventListener("click", addTask);

function addTask() {
    let text = input.value;

    if (text === "") return;

    let li = document.createElement("li");
    li.textContent = text;

    // delete on click
    li.addEventListener("click", function () {
        li.remove();
    });

    list.append(li);
    input.value = "";
}
let darkBtn = document.getElementById("darkBtn");

darkBtn.addEventListener("click", function () {
    document.body.classList.toggle("dark");
});
