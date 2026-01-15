from pyscript import document 

def convert_to_celsius(event):
    f = document.getElementById("fahrenheit").value
    
    if f == "":
        document.getElementById("result").innerHTML = "Please enter a temperature"
        return
    
    c = (float(f) - 32) * 5/9
    fever = "You have a FEVER" if c >= 39 else "No fever"
    
    document.getElementById("result").innerHTML = f"{f} Fahrenheit = {c:.2f} Celsius - {fever}"
