document.addEventListener("DOMContentLoaded", () => {

const fileInput = document.getElementById("receiptFile");
const preview = document.getElementById("preview");
const extractBtn = document.getElementById("extractBtn");
const result = document.getElementById("result");
const progressBar = document.getElementById("progressBar");

let lastResponse = null;

if(fileInput){

    fileInput.addEventListener("change", () => {

        const file = fileInput.files[0];

        if(!file) return;

        preview.src = URL.createObjectURL(file);

        preview.style.display = "block";

    });

}

function updateProgress(value){

    if(progressBar){

        progressBar.style.width = value + "%";

    }

}

function animateConfidence(target){

    const value = document.getElementById("confidenceValue");

    const circle = document.getElementById("confidenceCircle");

    if(!value || !circle) return;

    let current = 0;

    const timer = setInterval(()=>{

        current++;

        value.textContent = current + "%";

        circle.style.background =
        `conic-gradient(
            #7C3AED ${current}%,
            #E5E7EB ${current}%
        )`;

        if(current>=target){

            clearInterval(timer);

        }

    },15);

}

extractBtn.addEventListener("click", async ()=>{

    try{

        const file = fileInput.files[0];

        if(!file){

            alert("Select a file");

            return;

        }

        const mode =
        document.querySelector(
        'input[name="modelType"]:checked'
        ).value;

        const formData = new FormData();

        formData.append("file",file);

        formData.append("mode",mode);

        updateProgress(20);

        const response = await fetch("/upload",{

            method:"POST",

            body:formData

        });

        updateProgress(70);

        const data = await response.json();

        updateProgress(100);

        lastResponse = data;

        displayResult(data);

    }

    catch(err){

        console.error(err);

        result.innerHTML="<h2>Error Processing Document</h2>";

    }


    function displayResult(data){

    const classification = data.classification;
    const parsed = data.parsed_data;
    const validation = data.validation;

    animateConfidence(
        Math.round(classification.confidence)
    );

    const jsonOutput =
    document.getElementById("jsonOutput");

    if(jsonOutput){

        jsonOutput.textContent =
        JSON.stringify(data,null,4);

    }

    let parsedHTML = "";

    Object.entries(parsed).forEach(([key,value])=>{

        parsedHTML += `
        <tr>
            <td><b>${key}</b></td>
            <td>${value ?? "-"}</td>
        </tr>
        `;

    });

    let validationHTML = "";

    if(validation.length===0){

        validationHTML =
        "<p style='color:green;'>✅ Validation Passed</p>";

    }

    else{

        validationHTML =
        "<ul>";

        validation.forEach(item=>{

            validationHTML +=
            `<li>${item.field} : ${item.message}</li>`;

        });

        validationHTML +=
        "</ul>";

    }

    result.innerHTML = `

    <h2>${classification.document_type}</h2>

    <p>
    Confidence :
    <b>${classification.confidence}%</b>
    </p>

    <h3>Parsed Fields</h3>

    <table
        style="
        width:100%;
        border-collapse:collapse;
        ">

        ${parsedHTML}

    </table>

    <br>

    <h3>Validation</h3>

    ${validationHTML}

    `;
}

/* =========================
DOWNLOAD JSON
========================= */

const downloadJsonBtn =
document.getElementById("downloadJsonBtn");

if(downloadJsonBtn){

downloadJsonBtn.addEventListener("click",()=>{

    if(!lastResponse){

        alert("No document processed.");

        return;

    }

    const blob = new Blob(
        [
            JSON.stringify(lastResponse,null,4)
        ],
        {
            type:"application/json"
        }
    );

    const url =
    URL.createObjectURL(blob);

    const a =
    document.createElement("a");

    a.href = url;

    a.download =
    "document.json";

    a.click();

});

}


/* =========================
DOWNLOAD CSV
========================= */

const downloadCsvBtn =
document.getElementById("downloadCsvBtn");

if(downloadCsvBtn){

downloadCsvBtn.addEventListener("click",()=>{

    if(!lastResponse){

        alert("No document processed.");

        return;

    }

    let csv = "Field,Value\n";

    Object.entries(
        lastResponse.parsed_data
    ).forEach(([key,value])=>{

        csv += `"${key}","${value}"\n`;

    });

    const blob = new Blob(
        [csv],
        {
            type:"text/csv"
        }
    );

    const url =
    URL.createObjectURL(blob);

    const a =
    document.createElement("a");

    a.href = url;

    a.download =
    "document.csv";

    a.click();

});

}


/* =========================
DOWNLOAD EXCEL
========================= */

const downloadExcelBtn =
document.getElementById("downloadExcelBtn");

if(downloadExcelBtn){

downloadExcelBtn.addEventListener("click",()=>{

    if(!lastResponse){

        alert("No document processed.");

        return;

    }

    const worksheet =
    XLSX.utils.json_to_sheet(
        [lastResponse.parsed_data]
    );

    const workbook =
    XLSX.utils.book_new();

    XLSX.utils.book_append_sheet(
        workbook,
        worksheet,
        "Document"
    );

    XLSX.writeFile(
        workbook,
        "document.xlsx"
    );

});

}

});

});

