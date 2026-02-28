function generatePassword() {

    const length = document.getElementById("length").value;
    const letters = document.getElementById("letters").checked;
    const numbers = document.getElementById("numbers").checked;
    const symbols = document.getElementById("symbols").checked;
    const exclude = document.getElementById("exclude").value;

    fetch("/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            length: length,
            letters: letters,
            numbers: numbers,
            symbols: symbols,
            exclude: exclude
        })
    })
    .then(res => res.json())
    .then(data => {

        if (data.error) {
            alert(data.error);
        } else {
            document.getElementById("result").value = data.password;
        }

    });
}


function copyPassword() {

    const result = document.getElementById("result");

    if (result.value === "") {
        alert("No password to copy");
        return;
    }

    result.select();
    document.execCommand("copy");

    alert("Password copied to clipboard");
}
s