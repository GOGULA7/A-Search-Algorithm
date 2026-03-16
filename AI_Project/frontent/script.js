async function runAlgorithm(){

let input = document.getElementById("weights").value;

let weights = input.split(" ").map(Number);

let response = await fetch("http://127.0.0.1:5000/run",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({weights:weights})

});

let data = await response.json();

document.getElementById("output").textContent = data.output;

}