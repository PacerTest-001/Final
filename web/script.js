const add_tab_button = document.getElementById("add-tab")
const add_task_button = document.getElementById("add_task")

// alert("HELLO!")
// console.log(add_tab_button);
add_tab_button.addEventListener("click", function() {
    tab_name = prompt("What would you like the tab to be named?")
    if (tab_name == "" || tab_name == null) {
        eel.add_tab(tab_name)
    }
})

async function update() {
    const response = await fetch("application/data.json")
    const data = await response.json();

    const list_tabs = document.getElementById("tab-list")
    const list_tasks = document.getElementById("tasks")

    list_tabs.innerHTML = ""
    list_tasks.innerHTML = ""

    for (let tab in data.tabs) {
        // ADD HTML CODE

        let tab_element = document.createElement("button")
        tab_element.classList.add("tab_button")
        tab_element.textContent = tab

        list_tabs.appendChild(tab_element)

        tab_element.addEventListener("click", function() {
            eel.set_tab(tab)
            update()
        })

        for (let task in data.tabs[tab]) {
            // ADD HTML CODE
            let task_container = document.createElement("div")
            task_container.classList.add("task_area")

            let task_name = document.createElement("h1")
            task_name.classList.add("task_name")
            task_name.textContent = task

            let task_description = document.createElement("textarea")
            task_description.value = data.tabs[tab][task].description

            let task_date = document.createElement("h5")
            task_date.textContent = "Date Added: "+ data.tabs[tab][task].date_added

            // I am not high enough brain function to worry about urgent right now.

            task_container.appendChild(task_name)
            task_container.appendChild(task_description)
            task_container.appendChild(task_date)

            list_tasks.appendChild(task_container)
        }
    }
}

update()