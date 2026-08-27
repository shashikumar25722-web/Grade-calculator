function createSubjectInputs() {
    const numSubjects = Number(document.getElementById("numSubjects").value);
    const container = document.getElementById("subjectsContainer");
    const calculateBtn = document.getElementById("calculateBtn");
    const result = document.getElementById("result");

    container.innerHTML = "";
    result.style.display = "none";

    if (numSubjects <= 0 || !Number.isInteger(numSubjects)) {
        alert("Please enter a valid number of subjects.");
        calculateBtn.style.display = "none";
        return;
    }

    for (let i = 1; i <= numSubjects; i++) {
        const div = document.createElement("div");
        div.className = "subject";

        div.innerHTML = `
            <label for="subject${i}">Subject ${i} Marks (0-100)</label>
            <input 
                type="number"
                id="subject${i}"
                min="0"
                max="100"
                step="0.01"
                placeholder="Enter marks"
            >
        `;

        container.appendChild(div);
    }

    calculateBtn.style.display = "block";
}

function calculateResult() {
    const numSubjects = Number(document.getElementById("numSubjects").value);

    let total = 0;

    for (let i = 1; i <= numSubjects; i++) {
        const marksInput = document.getElementById(`subject${i}`);
        const marks = Number(marksInput.value);

        if (marksInput.value === "" || marks < 0 || marks > 100) {
            alert(`Please enter valid marks between 0 and 100 for Subject ${i}.`);
            marksInput.focus();
            return;
        }

        total += marks;
    }

    const percentage = total / numSubjects;

    let grade;

    if (percentage >= 90) {
        grade = "A+";
    } else if (percentage >= 80) {
        grade = "A";
    } else if (percentage >= 70) {
        grade = "B";
    } else if (percentage >= 60) {
        grade = "C";
    } else if (percentage >= 50) {
        grade = "D";
    } else {
        grade = "F";
    }

    document.getElementById("totalMarks").textContent =
        `${total.toFixed(2)} / ${numSubjects * 100}`;

    document.getElementById("percentage").textContent =
        `${percentage.toFixed(2)}%`;

    document.getElementById("grade").textContent = grade;

    document.getElementById("result").style.display = "block";
}
