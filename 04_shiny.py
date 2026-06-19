# -*- coding: utf-8 -*-
"""
Programming in Python II - Lecture Script 04

Author -- Rainer Dangl
Contact -- dangl@ml.jku.at

###############################################################################

The following copyright statement applies to all code within this file.

Copyright statement:
This material, no matter whether in printed or electronic form, may be used for
personal and non-commercial educational use only. Any reproduction of this
material, no matter whether as a whole or in parts, no matter whether in 
printed or in electronic form, requires explicit prior acceptance of the 
authors.

###############################################################################
"""

###############################################################################
################# Advanced Visualization with Shiny for Python ################
###############################################################################


###############################################################################
# 01: Intro
###############################################################################

# Shiny is a web application framework that has been developed originally for R
# and it allows to create interactive web applications without the need to code 
# anything in HTML/CSS/JavaScript (if we don't want to). With the Shiny module 
# we can do the same in Python.

# There are two main versions of Shiny: Core and Express. In this script we 
# will focus primarily on Express, as it is more optimized towards the style of
# programming in Python. However, it still doesn't hurt to know the Core syntax
# too, as it covers more functionality (Express is a rather recent development)
# and in practice you might see Shiny Core code quite often as its structure 
# was carried over from the R version of the module.

# IMPORTANT: do not just run this script: that won't work. You have to copy and
# paste the example app that you want to run into a separate app.py file and
# run it with 'shiny run --reload --launch-browser --port=0 app.py' on the 
# system terminal. Alternatively, you can also install the shiny extension for 
# VS Code and run it directly from the editor. All imports are done for each 
# example app, so all examples are standalone.

# Some of these examples are taken from the official Shiny documentation:
# https://shiny.posit.co/py/docs/overview.html
# For more examples and detailed documentation, please have a look there 
# as well.


###############################################################################
# 02: Basics of UI and Inputs/Output
###############################################################################

from shiny import ui
from shiny.express import input, render, ui

# There are lots on possible input elements. In the UI submodule, we therefore
# have lots of functions available (they return HTML code of the respective UI
# element).
# Note: very input elements has to have an ID that we can use to access the 
# value later in our reactive functions.
ui.input_text(id="myText", label="Enter some text please", value="")


# If we want to display the entered text on the website, we need to define a 
# function that returns the desired object - in this case a simple string. Then
# we use the decorator to turn our function into a reactive one. The input 
# object is automatically created and we use it to access the values of our
# input UI elements. For every ID we have a corresponding method of our input
# object that returns the value. This is now the reactive component - if the 
# text in the textbox changes ('invalidates' - meaning the current value of 
# input.myText() is not valid any more), this will trigger a re-evaluation of 
# the render function and thus of the content on the website.
@render.text
def display_text():
    return f"You have entered the following text: {input.myText()}"

# Now we can run the app and see the result. The text that we enter in the
# textbox will be displayed below it.


###############################################################################
# 03: More Input Elements
###############################################################################

# There are many more input elements available in Shiny Express. Here are some
# examples (all of them return HTML code for the respective UI element, just
# as in the example above):

# Checkbox
ui.input_checkbox(id="myCheckbox", label="Check me", value=False)

# Slider
ui.input_slider(id="mySlider", label="Choose a number", 
                min=0, max=100, value=50)

# Dropdown
ui.input_select(id="mySelect", label="Choose an option", 
                choices=["Option 1", "Option 2", "Option 3"], 
                selected="Option 1")

# Radio buttons
ui.input_radio_buttons(id="myRadio", label="Choose an option",
                       choices=["Option 1", "Option 2", "Option 3"], 
                       selected="Option 1")

# Date picker
ui.input_date(id="myDate", label="Choose a date", value="2022-01-01")

# File upload
ui.input_file(id="myFile", label="Upload a file")

# Password input
ui.input_password(id="myPassword", label="Enter a password")

# Text area
ui.input_text_area(id="myTextarea", label="Enter some text", value="")
# Note: the text area is a multi-line text input field

# Dark mode switcher
ui.input_dark_mode(id="myDarkMode", value=False)


###############################################################################
# 04: Basics of Reactive Functions
###############################################################################

# In section 02 we have already seen how reactivity basically works. In the 
# following we see how we can use reactive functions to create more complex 
# interactions between different input elements.

# Let's say we have a slider and a text input field. We want to display the
# value of the slider multiplied by the number of characters in the text input
# field:

from shiny import ui
from shiny.express import input, render, ui

ui.input_text(id="myText", label="Enter some text:", value="")
ui.input_slider(id="mySlider", label="Choose a number", min=0, max=10, value=5)

@render.text
def display_result():
    return f"The result is: {input.mySlider() * len(input.myText())}"

# Note that here the output will update whenever the value of the slider OR the
# text in the input field changes. Both of these events will trigger a
# re-evaluation of the display_result function. 


###############################################################################
# 05: Reactive Events
###############################################################################

# We can also create reactive functions that are triggered by events. For 
# example, we can create a button that triggers a reactive function when it is 
# clicked.

# We have to import the reactive module to use the decorator. This is only 
# implemented in the shiny core module.
from shiny import reactive
from shiny.express import input, render, ui

# Numeric input - saves us from having to convert the input to a number and/or
# handle invalid inputs
ui.input_numeric(id="myNumber", label="Enter some number:", value=0)
ui.input_slider(id="mySlider", label="Choose a number", min=0, max=10, value=5)
ui.input_action_button(id="myButton", label="Calculate")

# The reactive decorator now takes an additional argument: the event that 
# should trigger the function. In this case it is the button click event. Note 
# that myButton does not have parentheses after it - this is because it is not
# a function, but an event object. Also, we are using two decorators here: we 
# still also need the render decorator to specify what should be displayed on
# the website.
@render.text
@reactive.event(input.myButton)
def display_result():
    return f"The result is: {input.mySlider() * input.myNumber()}"

# Now the reactivity only depends on the button click event. Changes in the 
# numeric input and the slider do not immediately trigger a re-evaluation of
# the display_result function.


###############################################################################
# 06: Reactive Effects
###############################################################################

# Sometimes, we don't need the reactive function to return anything, we only 
# want to use some side effect. For example, we can create a reactive
# function that logs every action the user takes.

from shiny import reactive
from shiny.express import input, render, ui
from datetime import datetime

ui.input_text(id="myText", label="Enter some text:", value="")
ui.input_checkbox_group(id="myCheckboxes", label="Choose some options",
                        choices=["Option 1", "Option 2", "Option 3"], 
                        selected=["Option 1", "Option 2"])
ui.input_slider(id="mySlider", label="Choose a number", min=0, max=10, value=5)
ui.input_action_button(id="myButton", label="Calculate")

@reactive.effect
def log_stuff():
    with open("log.txt", "a") as f:
        f.write(f"State of App at {datetime.now().strftime('%H:%M:%S')}:\n")
        f.write(f"Text: {input.myText()}\n")
        f.write(f"Checkboxes: {input.myCheckboxes()}\n")
        f.write(f"Slider: {input.mySlider()}\n")
        f.write(f"Button was clicked: {input.myButton()}\n")
        f.write("----------------------------------------------------------\n")

# This function will write the state of the application to a log file every 
# time one of the input elements invalidates or the button is clicked.


###############################################################################
# 07: Reactive Values
###############################################################################

# Reactive values are, just as the input object, a reactive dependency that we
# can use to enable reactivity in our functions. They are quite useful when we
# want to store some state that is not directly related to the input elements.

from shiny import reactive
from shiny.express import input, render, ui
import matplotlib.pyplot as plt

ui.input_numeric(id="myHeight", label="Enter your body height:", value="")
ui.input_action_button(id="myButton", label="Submit")

# We create a list as a reactive value to keep track of the values that the
# user has entered.
values_entered = reactive.value([])

# Here we add the value to the list whenever the button is clicked.
# IMPORTANT: mutable objects are problematic in shiny, because in-place changes
# to the object will not trigger a re-evaluation of the reactive function. 
# Therefore, the append method does not work here, we have to create a new list
# and assign it to the reactive value instead.
@reactive.effect
@reactive.event(input.myButton)
def store_values():
    values_entered.set(values_entered() + [input.myHeight()])

# render.plot and render.text now do not depend on the input object, but on the
# reactive value. This means that the plot will update whenever the list of 
# values changes, not when the input element changes.
@render.plot
def display_values():
    plt.hist(values_entered(), bins=30)

@render.text
def print_values():
    return f"Values entered: {values_entered()}"

###############################################################################
# 08: Reactive Calculations
###############################################################################

# It is usually inefficient to do the same computation multiple times in 
# several places in your program. It's the same story here: if we want to 
# re-use a particular value that we have computed in several output elements,
# we can use a reactive calculation.

from shiny import reactive
from shiny.express import input, render, ui

ui.input_numeric(id="myNumber1", label="Enter value 1:", value=0)
ui.input_numeric(id="myNumber2", label="Enter value 2:", value=0)

@reactive.calc
def result():
    return input.myNumber1() * input.myNumber2()

@render.text
def display_result():
    return f"The multiplication of the two values is: {result()}"

@render.text
def display_result_squared():
    return f"The multiplication of the two values squared is: {result() ** 2}"


###############################################################################
# 09: File Upload/Download
###############################################################################

# We can of course also upload and download files. Unfortunately, accessing the
# file is not just as simple as with the other input elements. The input_file()
# function returns a dataframe (one row for each file uploaded as there can 
# be multiple) and there are the following columns:

# - name: the name of the file as provided by the browser (not the path!)
# - type: the MIME type of the file
# - size: the size of the data in bytes
# - datapath: the path to a temporary file that contains the uploaded data

from shiny import reactive
from shiny.express import input, render, ui
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import io

ui.input_file(id="myFile", label="Upload dataset")

data = reactive.value(None)

@reactive.effect
@reactive.event(input.myFile)
def _():
    data.set(pd.read_csv(input.myFile()[0]["datapath"]))

@render.data_frame
def display_table():
    return data.get() if data.get() is not None else pd.DataFrame()

# To implement download functionality we, apart from the respective decorator,
# need to use a string buffer (for csv files) or a byte buffer (for images), 
# like in the example below. As we are writing to a buffer, python expects an 
# iterable stream of data - thus we need to turn our function into a generator
# with the yield statement instead of return.

ui.div(class_="mt-3") # add some space

@render.download(label="Download data", filename="data.csv")
def download_data():
    if data.get() is not None:
        with io.StringIO() as output:
            data.get().to_csv(output, index=False)
            yield output.getvalue() 

ui.div(class_="mt-3")

@render.download(label="Download pairplot", filename="pairplot.svg")
def download_pairplot():
    if data.get() is not None:
        d = data.get()
        sns.pairplot(d)
        with io.BytesIO() as output:
            plt.savefig(output, format='svg')
            plt.close()
            yield output.getvalue()

###############################################################################
# 10: Isolate reactive elements
###############################################################################

# Sometimes we use a reactive element in a render function, but we do not want 
# to trigger the reactivity if the reactive element changes. This can be done 
# with reactive.isolate(). In principle, this is the counterpart to using the 
# reactive.event decorator. The latter is usually the preferred way as it is 
# immediately obvious to which input element the function will react. Still, 
# isolating a specific value can come in handy sometimes - for example if you 
# have lots of input elements in a render function that should trigger 
# reactivity and only one specific element that should be isolated. Then it 
# might be more efficient to use isolate instead of enumerating all reactive
# elements in reactive.event.

import matplotlib.pyplot as plt
import numpy as np

from shiny import reactive
from shiny.express import input, render, ui

ui.input_slider("n", "Number of observations", min=0, max=1000, value=500)
ui.input_action_button("go", "Go!", class_="btn-success")


@render.plot(alt="A histogram")
def plot():
    input.go()
    with reactive.isolate():
        np.random.seed(19680801)
        x = 100 + 15 * np.random.randn(input.n())

    fig, ax = plt.subplots()
    ax.hist(x, bins=30, density=True)
    return fig


###############################################################################
# 11: Layouts
###############################################################################

# In Shiny Express, the most basic layout is the column layout. This is the
# default layout and it arranges the UI elements in a single column, according
# to the order in which they are defined. There are however other layouts
# that are relatively easy to use.

# Multiple columns layout (with set height)

from shiny import reactive
from shiny.express import input, render, ui
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from pandas import DataFrame

i = load_iris()
iris = DataFrame(i.data, columns=i.feature_names)

ui.input_select(id="mySelect", label="Choose a feature",
                choices=["sepal length (cm)", "sepal width (cm)"
                         , "petal length (cm)", "petal width (cm)"],
                selected="sepal length (cm)")


with ui.layout_columns(height="300px"):
    @render.plot
    def display_hist():
        plt.hist(iris[input.mySelect()], bins=30)

    @render.plot
    def display_boxplot():
        plt.boxplot(iris[input.mySelect()])
    
    # use render.data_frame to display a pandas DataFrame, render.table
    # will display a simple HTML table (less interactive and breaks the height)
    @render.data_frame
    def display_table():
        return iris
    

# Sidebar/Multi-page layout
# We can of course place the UI elements in different panels, which can be
# accessed via tabs or a sidebar. Naturally we can put multiple UI elements in
# each panel. As you can see in lines 456-457, we can also nest layouts within
# each other.
from shiny import reactive
from shiny.express import input, render, ui
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from pandas import DataFrame

i = load_iris()
iris = DataFrame(i.data, columns=i.feature_names)

with ui.sidebar():
    ui.input_select(id="mySelect", label="Choose a feature",
                    choices=["sepal length (cm)", "sepal width (cm)"
                             , "petal length (cm)", "petal width (cm)"],
                    selected="sepal length (cm)")
    ui.input_action_button(id="myButton", label="Update")


with ui.nav_panel("Plots"):
    with ui.layout_columns():
        @render.plot
        @reactive.event(input.myButton)
        def display_hist():
            plt.hist(iris[input.mySelect()], bins=30)

        @render.plot
        @reactive.event(input.myButton)
        def display_boxplot():
            plt.boxplot(iris[input.mySelect()])

with ui.nav_panel("Table"):   
    # We use render.data_frame to display a pandas DataFrame, render.table
    # will display a simple HTML table (less interactive and breaks the height)
    @render.data_frame
    def display_table():
        return iris
    

###############################################################################
# 12: Adding Widgets
###############################################################################

# In Shiny Express, we can add widgets (ipywidgets) such as plotly graphs, 
# pydeck maps, etc. to our app. Typically, we need to use the @render_widget 
# (mind the underscore instead of the dot), but there are a lot of decorators
# specific to some packages available in the shinywidgets module.

from shiny.express import input, ui
from shinywidgets import render_plotly
from palmerpenguins import load_penguins
import plotly.express as px

ui.input_selectize(
    "var", "Select variable",
    choices=["bill_length_mm", "body_mass_g"]
)

@render_plotly
def hist():
    df = load_penguins()
    return px.histogram(df, x=input.var())



###############################################################################
# 13: Updating UI
###############################################################################

# We can also use reactive functions to modify UI elements. This is especially
# convenient when we upload files and change parts of the UI accordingly.

from shiny import reactive
from shiny.express import input, render, ui
import pandas as pd
import matplotlib.pyplot as plt

ui.h1("Scatter plot from a csv file")

with ui.sidebar():
    ui.input_file(id="myFile", label="Upload a csv file", accept=".csv")    

    # The choices argument of the select input element is an empty list, we 
    # will update it later in a reactive function.
    ui.input_selectize(id="mySelect", label="Choose a column", 
                       choices=[], selected="", multiple=True)
    ui.input_action_button("plotButton", "Plot")

# update_choices() does not have a return value but rather updates the choices
# of the select input element. This is done when input.myFile() changes.
@reactive.effect
@reactive.event(input.myFile)
def update_choices():
    file_info = input.myFile()
    if file_info:
        df = pd.read_csv(file_info[0]["datapath"])
        choices = df.columns.values.tolist()
        ui.update_selectize("mySelect", choices=choices)

@render.plot
@reactive.event(input.plotButton)
def show_scatter():
    data = pd.read_csv(input.myFile()[0]["datapath"])
    return plt.scatter(data[input.mySelect()[0]],
                       data[input.mySelect()[1]])
                

###############################################################################
# 14: Some more dynamic UI
###############################################################################

# We can also make the visibility of an input element dependent on the value of
# another input element:

from shiny.express import ui, render, input

ui.input_checkbox('checkbox', 'Show radio buttons')

with ui.panel_conditional('input.checkbox'):
    ui.input_radio_buttons('radio', 'I want to show:',
                           choices=['Slider', 'Dropdown', 'Dark Mode'])
    
    with ui.panel_conditional('input.checkbox && input.radio == "Slider"'):
        ui.input_slider('slider', 'Slider', min=0, max=100, value=50)

    with ui.panel_conditional('input.checkbox && input.radio == "Dropdown"'):
        ui.input_select('dropdown', 'Dropdown', choices=['A', 'B', 'C'])

    with ui.panel_conditional('input.checkbox && input.radio == "Dark Mode"'):
        ui.input_dark_mode()


# Or render UI elements dynamically:

from shiny import reactive
from shiny.express import input, render, ui

ui.input_action_button("add", "Add more controls")


@render.ui
@reactive.event(input.add)
def moreControls():
    return [
        ui.input_slider("n", "N", min=1, max=1000, value=500),
        ui.input_text("label", "Label"),
    ]

# Or insert/remove UI elements at a certain position:

from shiny import reactive
from shiny.express import input, ui

ui.input_action_button("add", "Add UI")
ui.input_action_button("remove", "Remove UI")


@reactive.effect
@reactive.event(input.add)
def _():
    ui.insert_ui(
        ui.input_text("txt" + str(input.add()), "Enter some text"),
        selector="#remove",
        where="afterEnd")
# The selector argument is a JQuery selector that specifies where the new UI
# element should be inserted (and where, as specified in the respective 
# argument). In this case, the new input text element will be inserted after
# the button with the ID "remove".

@reactive.effect
@reactive.event(input.remove)
def _():
    ui.remove_ui(selector="div:has(input[type='text']):last")
# For remove_ui, we have to specify again a JQuery selector that determines
# which elements should be removed. Here we remove the added input text element
# that was added last.

###############################################################################
# 15: Advanced Dynamic UI
###############################################################################

from shiny.express import input, render, ui, expressify

ui.input_text("name", "Name", "Socrates")
ui.input_text("years", "Years", "470-399 BC")

# Here we want to reactively render UI elements on a card. We are faced with 
# three problems:
# 1. We need a return value that @render.ui can handle
# 2. The card is a complex UI element that we cannot return directly
# 3. In function definitions as we know them, expressions such as input.years()
#    would not work, because the string that it stands for is not assigned 
#    anywhere or evaluated in any way.

# We solve this by:
# 1. Using ui.hold() to prevent the UI object that it encapsulates from 
#    rendering immediately. Rather, use the handle person_card to return it.
# 2. We use @expressify to ensure that all expressions in the function are 
#    evaluated like they would be in interactive mode.
# 3. We use the @render.ui decorator to ensure reactivity and render to UI 
#    object.

@render.ui
@expressify
def person():
    with ui.hold() as person_card:
        with ui.card(class_="mt-3"):
            ui.h3(input.name())
            input.years()
    return person_card

# We can actually combine these three solutions into one single decorator:

@render.express
def person():
    with ui.card(class_="mt-3"):
        ui.h3(input.name())
        input.years()


###############################################################################
# 16: Shiny Core
###############################################################################

# Shiny Core is the original version of Shiny that was developed for R. It is
# more flexible than Shiny Express, but it is also more complex and has a 
# steeper learning curve.

# Here we translate the example from section 10 to Shiny Core syntax. Note that
# now we have to use the ui and render functions from the shiny module, not 
# from shiny.express. Also, the reactive decorator is not needed anymore, as 
# the reactivity is handled differently in Shiny Core.

from shiny import App, ui, render, reactive
import pandas as pd
import matplotlib.pyplot as plt

# UI elements are defined as nested function calls here and encapsulated in the
# ui.page_fluid function. Note that now we also need to define output elements.
# That wasn't necessary in Shiny Express, as the render functions took care of
# that. Here we have to define the output elements explicitly.
app_ui = ui.page_fluid(
    ui.h1("Scatter plot from a csv file"),
    ui.layout_sidebar(
        ui.sidebar(
            ui.input_file("myFile", "Upload a csv file", accept=".csv"),
            ui.input_selectize("mySelect", "Choose a column", 
                               choices=[], selected="", multiple=True),
            ui.input_action_button("plotButton", "Plot")
        ),
        ui.page_auto(
            ui.output_plot("show_scatter")
        )
    )
)

# The server function handles the reactivity. It takes the input, output and
# session objects as arguments. Here, the rendering of the reactive output is
# done a little differently: now, the name of the function that creates the 
# output element has to be the same as the id that we assigned to the output
# element in the app_ui.
def server(input, output, session):
    
    @reactive.effect
    @reactive.event(input.myFile)
    def update_choices():
        file_info = input.myFile()
        if not file_info:
            return
    
        df = pd.read_csv(file_info[0]["datapath"])
        choices = df.columns.tolist()
        
        ui.update_selectize("mySelect", choices=choices)

    @render.plot
    @reactive.event(input.plotButton)
    def show_scatter():
        file_info = input.myFile()
        if not file_info or len(input.mySelect()) < 2:
            return None
        
        df = pd.read_csv(file_info[0]["datapath"])
        x_column = input.mySelect()[0]
        y_column = input.mySelect()[1]
        
        plt.figure()
        plt.scatter(df[x_column], df[y_column])
        plt.xlabel(x_column)
        plt.ylabel(y_column)
        plt.title("Scatter Plot")
        return plt.gcf()

# Finally, we create the app object with the app_ui and server function and run
# the app.
app = App(app_ui, server)

# As you can see, Shiny Core syntax is a bit more verbose and complex than
# Shiny Express. We don't cover Shiny Core in more detail in this script, but 
# it is definitely worth exploring if you require more flexibility especially
# with regard to the UI.


###############################################################################
# 17: Advanced Features
###############################################################################

# There are many more features in Shiny that we have not covered in this 
# script. Some of them are:

# - Custom CSS: we can add custom CSS to our app to style it the way we want
# - Custom JavaScript: we can add custom JavaScript code to our app to add
#   interactivity that is not possible with Python alone
# - Custom HTML: we can add custom HTML code to our app to create more complex
#   UI elements
# - Custom components: we can create custom components that can be reused in
#   different apps

# For more information on these features, please refer to the official Shiny
# documentation: https://shiny.rstudio.com/

###############################################################################
