// This is the javascript script.

// eel.{something} is a python script.

// First we get both buttons and since they are not going to be changing.
// we use const.
const add_tab_button = document.getElementById("add-tab")
const add_task_button = document.getElementById("add_task")

// This adds a listener which allows the user to add tabs.
add_tab_button.addEventListener("click", function() {
    // prompt the user for what they want the name of the tab to be.
    tab_name = prompt("What would you like the tab to be named?")
    // If they don't have a name or for some reason the tab_name comes back as null
    // then we just return.
    if (tab_name == "" || tab_name == null) {
        return
    }
    eel.add_tab(tab_name)

    // Update the ui to match the data.
    update()
})

// This button allows for adding tasks.
add_task_button.addEventListener("click", function(){
    // prompt for the name of the task.
    task_name = prompt("What would you like the task name to be?")
    if (task_name == "" || task_name == null) {
        return
    }
    eel.add_task(task_name)
    
    // update ui.
    update()
})

// This is the code that updates the ui.
// (since I am not running this every 1/60th of a second we can do this.)
async function update() {
    // get the raw data from the json.
    const response = await fetch("application/data.json")

    // Convert it into something that javascript can read and dig into.
    const data = await response.json();

    // Get the html elements. (from their ID)
    const list_tabs = document.getElementById("tab-list")
    const list_tasks = document.getElementById("tasks")

    // This is reseting the inside of the html to nothing.
    list_tabs.innerHTML = ""
    list_tasks.innerHTML = ""

    // For loop to go through the data for tabs.
    for (let tab in data.tabs) {
        // This is creating the button for the html.
        let tab_element = document.createElement("button")

        // We add a special class to this so we can identify it later.
        // Or if we want the css code do something to it.
        tab_element.classList.add("tab_button")
        // tab is a string and is the name of the tab.
        tab_element.textContent = tab

        // This is what sets the newly created html in place.
        list_tabs.appendChild(tab_element)

        // context menu was the only way I could find out how to delete the tab
        // with a right click.
        tab_element.addEventListener("contextmenu", function() {
            // deletes the tab from the raw data.
            delete data.tabs[tab]
            // sets the data as the new json.
            eel.send_data(data)
            // updates.
            update()
        })
        // When clicked we swap over to what tab we click on.
        tab_element.addEventListener("click", function() {
            // eel.send_data(data)

            // sets the tab in python.
            eel.set_tab(tab)
            //updates.
            update()
        })

        // Now if we are not focusing on the current tab in the loop then we will
        // just continue on to the next index
        if ((await eel.is_focus()()) != tab){
            continue
        }

        // Now this is what handles all the tasks.
        for (let task in data.tabs[tab]) {
            // This is the containter for all the task info.
            // task_name, what the user written, and the date added.
            let task_container = document.createElement("div")
            // Adding the ID for seeking later.
            task_container.classList.add("task_area")

            // The name of the task.
            let task_name = document.createElement("h1")
            // ID
            task_name.classList.add("task_name")
            // Setting the name.
            task_name.textContent = task

            // This is where the user can write, so it is a textarea.
            let task_description = document.createElement("textarea")
            // Sets the value to the current data.
            task_description.value = data.tabs[tab][task].description

            // Every time it changes it will save to the data.
            task_description.addEventListener("change", function(){
                // Sets it
                data.tabs[tab][task]["description"] = task_description.value
                // Ships it
                eel.send_data(data)

                // updates.
                update()
            })

            // This is just for date added.
            let task_date = document.createElement("h5")
            task_date.textContent = "Date Added: "+ data.tabs[tab][task].date_added
            task_date.classList.add("date_info")

            // The delete button.
            let delete_button = document.createElement("button")
            delete_button.textContent = "X"
            delete_button.classList.add("remove_button")

            // When you click delete.
            delete_button.addEventListener("click", function(){
                // removes the task from the tab.
                delete data.tabs[tab][task]

                // eel.delete_task(task) <-- Caused issues.

                // Ships it
                eel.send_data(data)
                // updates.
                update()
            })

            // This is just me setting them inside of the html.
            task_container.appendChild(task_name)
            task_container.appendChild(task_description)
            task_container.appendChild(task_date)
            task_container.appendChild(delete_button)

            // finaly the last one which is setting it into the ui.
            list_tasks.appendChild(task_container)
        }
    }
}


// The first one because we need to show the ui.
update()