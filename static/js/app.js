document.addEventListener("DOMContentLoaded", () => {

 
/* =========================
   SCROLL REVEAL
========================= */

const reveals = document.querySelectorAll(".reveal");

const observer = new IntersectionObserver(
    entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("active");
            }
        });
    },
    {
        threshold: 0.1
    }
);

reveals.forEach(item => {
    observer.observe(item);
});
 

});

const fileInput =
document.getElementById("receiptFile");

const preview =
document.getElementById("preview");

const result =
document.getElementById("result");

const cameraBtn =
document.getElementById("cameraBtn");

const video =
document.getElementById("video");

const captureBtn =
document.getElementById("captureBtn");

const extractBtn =
document.getElementById("extractBtn");

const progressBar =
document.getElementById("progressBar");

const downloadJsonBtn =
document.getElementById(
    "downloadJsonBtn"
);

const downloadCsvBtn =
document.getElementById(
    "downloadCsvBtn"
);

const downloadExcelBtn =
document.getElementById(
    "downloadExcelBtn"
);

let capturedBlob = null;
let lastReceipt = null;

/* =========================
FILE PREVIEW
========================= */

if(fileInput){

 
fileInput.addEventListener(
    "change",
    function(){

        const file =
        this.files[0];

        if(!file) return;

        preview.src =
        URL.createObjectURL(file);

        preview.style.display =
        "block";
    }
);
 

}

/* =========================
OPEN CAMERA
========================= */

if(cameraBtn){

 
cameraBtn.addEventListener(
    "click",
    async () => {

        try{

            const stream =
            await navigator.mediaDevices.getUserMedia({
                video:true
            });

            video.srcObject =
            stream;

            video.style.display =
            "block";

            captureBtn.style.display =
            "inline-block";

        }
        catch(error){

            console.error(error);

            alert(
                "Unable to access camera"
            );

        }

    }
);
 

}

/* =========================
CAPTURE IMAGE
========================= */

if(captureBtn){

 
captureBtn.addEventListener(
    "click",
    () => {

        const canvas =
        document.createElement("canvas");

        canvas.width =
        video.videoWidth;

        canvas.height =
        video.videoHeight;

        const ctx =
        canvas.getContext("2d");

        ctx.drawImage(
            video,
            0,
            0
        );

        preview.src =
        canvas.toDataURL(
            "image/png"
        );

        preview.style.display =
        "block";

        canvas.toBlob(
            blob => {

                capturedBlob =
                blob;

                alert(
                    "Image Captured Successfully"
                );

            },
            "image/png"
        );

    }
);
 

}

/* =========================
PROGRESS BAR
========================= */

function updateProgress(value){

 
if(!progressBar) return;

progressBar.style.width =
value + "%";
 

}

/* =========================
CONFIDENCE ANIMATION
========================= */

function animateConfidence(target){

    const value =
    document.getElementById(
        "confidenceValue"
    );

    const circle =
    document.getElementById(
        "confidenceCircle"
    );

    let current = 0;

    const interval =
    setInterval(() => {

        current++;

        value.textContent =
        current + "%";

        circle.style.background =
        `conic-gradient(
            #7C3AED 0%,
            #A855F7 ${current}%,
            #E5E7EB ${current}%,
            #E5E7EB 100%
        )`;

        if(current >= target){

            clearInterval(
                interval
            );

        }

    },20);

}

/* =========================
EXTRACT RECEIPT
========================= */

if(extractBtn){

 
extractBtn.addEventListener(
    "click",
    async () => {

        try{

            let file =
            fileInput.files[0];

            if(
                !file &&
                capturedBlob
            ){

                file =
                new File(
                    [capturedBlob],
                    "camera_receipt.png",
                    {
                        type:"image/png"
                    }
                );

            }

            if(!file){

                alert(
                    "Please upload a receipt."
                );

                return;
            }

            const selectedMode =
            document.querySelector(
                'input[name="modelType"]:checked'
            );

            if(!selectedMode){

                alert(
                    "Please select extraction mode."
                );

                return;
            }

            const formData =
            new FormData();

            formData.append(
                "file",
                file
            );

            formData.append(
                "mode",
                selectedMode.value
            );

            result.innerHTML =
            `
            <h3>
            Processing Receipt...
            </h3>
            `;

            updateProgress(20);

            const response =
            await fetch(
                "/upload",
                {
                    method:"POST",
                    body:formData
                }
            );

            updateProgress(70);

            const data =
            await response.json();

            updateProgress(100);

            const receipt =
            data.llm_output;

            lastReceipt =
            receipt;

            console.log(receipt);

            const jsonViewer =
            document.getElementById(
                "jsonOutput"
            );

            if(jsonViewer){

                jsonViewer.textContent =
                JSON.stringify(
                    receipt,
                    null,
                    4
                );

            }


            /* =========================
               BASELINE
            ========================= */

            if(
                receipt.mode ===
                "baseline"
            ){

                result.innerHTML =
                `
                <h2>
                ⚙ Baseline Result
                </h2>

                <p>
                Items Found:
                ${receipt.items.length}
                </p>
                `;

            }


            /* =========================
               LLM
            ========================= */

            else if(
                receipt.mode ===
                "llm"
            ){

                result.innerHTML =
                `
                <h2>
                🧠 LLM Result
                </h2>

                <p>
                Items:
                ${receipt.items.length}
                </p>

                <p>
                Grand Total:
                ${receipt.grand_total}
                </p>
                `;

            }


            /* =========================
               HYBRID
            ========================= */

            else if(
                receipt.mode ===
                "hybrid"
            ){

                result.innerHTML =
                `
                <h2>
                🚀 Hybrid Analysis
                </h2>

                <p>
                Confidence:
                ${receipt.confidence}%
                </p>

                <p>
                Baseline Items:
                ${receipt.baseline.length}
                </p>

                <p>
                LLM Items:
                ${receipt.llm.items.length}
                </p>

                <p>
                Grand Total:
                ${receipt.llm.grand_total}
                </p>
                `;

                animateConfidence(
                    receipt.confidence
                );

            }

        }
        catch(error){

            console.error(error);

            result.innerHTML =
            `
            <h3>
            Error Processing Receipt
            </h3>
            `;

        }

    }
);

/* =========================
JSON Export
========================= */
 
}

downloadJsonBtn.addEventListener(
    "click",
    () => {

        if(!lastReceipt){

            alert(
                "No receipt available"
            );

            return;
        }

        const blob =
        new Blob(
            [
                JSON.stringify(
                    lastReceipt,
                    null,
                    4
                )
            ],
            {
                type:"application/json"
            }
        );

        const url =
        URL.createObjectURL(
            blob
        );

        const a =
        document.createElement(
            "a"
        );

        a.href = url;

        a.download =
        "receipt.json";

        a.click();

    }
);

/* =========================
CSV Export
========================= */

downloadCsvBtn.addEventListener(
    "click",
    () => {

        if(!lastReceipt){

            alert(
                "No receipt available"
            );

            return;
        }

        let items = [];

        if(
            lastReceipt.mode ===
            "baseline"
        ){

            items =
            lastReceipt.items;
        }

        else if(
            lastReceipt.mode ===
            "llm"
        ){

            items =
            lastReceipt.items;
        }

        else{

            items =
            lastReceipt.llm.items;
        }

        let csv =
        "Name,Price\n";

        items.forEach(
            item => {

                csv +=
                `"${item.name}",${item.price}\n`;

            }
        );

        const blob =
        new Blob(
            [csv],
            {
                type:"text/csv"
            }
        );

        const url =
        URL.createObjectURL(
            blob
        );

        const a =
        document.createElement(
            "a"
        );

        a.href =
        url;

        a.download =
        "receipt.csv";

        a.click();

    }
);

/* =========================
Excel Export
========================= */

downloadExcelBtn.addEventListener(
    "click",
    () => {

        if(!lastReceipt){

            alert(
                "No receipt available"
            );

            return;
        }

        let items = [];

        if(
            lastReceipt.mode ===
            "baseline"
        ){

            items =
            lastReceipt.items;
        }

        else if(
            lastReceipt.mode ===
            "llm"
        ){

            items =
            lastReceipt.items;
        }

        else{

            items =
            lastReceipt.llm.items;
        }

        const worksheet =
        XLSX.utils.json_to_sheet(
            items
        );

        const workbook =
        XLSX.utils.book_new();

        XLSX.utils.book_append_sheet(
            workbook,
            worksheet,
            "Receipt"
        );

        XLSX.writeFile(
            workbook,
            "receipt.xlsx"
        );

    }
);