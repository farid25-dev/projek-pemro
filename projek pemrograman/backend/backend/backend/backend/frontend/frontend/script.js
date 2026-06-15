
const API =
"https://backend-kamu.onrender.com";



function loadData(){


fetch(API+"/tanaman")

.then(r=>r.json())

.then(data=>{


let tabel="";


data.forEach(x=>{


tabel+=`

<tr>

<td>${x[0]}</td>
<td>${x[1]}</td>
<td>${x[2]}</td>

</tr>

`;


});


document.getElementById(
"data"
).innerHTML=tabel;


});

}
