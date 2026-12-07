const add_tab_button = document.getElementById("add-tab");

// alert("HELLO!")
console.log(add_tab_button);
add_tab_button.addEventListener("click", function() {
    tab_name = prompt("What would you like the tab to be named?");
    if (tab_name == "" || tab_name == null) {
        eel.add_tab(tab_name);
    }
});