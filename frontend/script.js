let bubbleChart, salaryChart, demandChart;

async function analyze() {
  const role = document.getElementById("roleSelect").value;
  const status = document.getElementById("status");

  if (!role) {
    status.innerText = "Please select a profession";
    return;
  }

  const key = role.toLowerCase();
  status.innerText = "Analyzing market data…";

  const res = await fetch(`http://127.0.0.1:5000/api/role/${key}`);
  const data = await res.json();

  if (data.error) {
    status.innerText = "Data not available";
    return;
  }

  document.getElementById("searchSection").hidden = true;
  document.getElementById("dashboard").hidden = false;

  document.getElementById("roleTitle").innerText = role;
  document.getElementById("salary").innerText = data.summary.salary;
  document.getElementById("growth").innerText = data.summary.growth;
  document.getElementById("demand").innerText = data.summary.demand;

  drawBubble(data.skills);
  drawSalary(data.salary_trend);
  drawDemand(data.demand_trend);
}


function drawBubble(skills) {
  if (bubbleChart) bubbleChart.destroy();

  bubbleChart = new Chart(document.getElementById("bubbleChart"), {
    type: "bubble",
    data: {
      datasets: skills.map(s => ({
        label: s.name,
        data: [{ x: Math.random()*10, y: Math.random()*10, r: s.demand/2 }],
        backgroundColor: "#6366f1"
      }))
    }
  });
}

function drawSalary(values) {
  if (salaryChart) salaryChart.destroy();

  salaryChart = new Chart(document.getElementById("salaryChart"), {
    type: "line",
    data: {
      labels: ["2019", "2020", "2021", "2022", "2023"],
      datasets: [{
        label: "Salary (LPA)",
        data: values,
        borderColor: "#6366f1",
        backgroundColor: "rgba(99,102,241,0.15)",
        tension: 0.4,
        fill: true,
        pointRadius: 4
      }]
    },
    options: {
      plugins: { legend: { display: false } },
      scales: {
        y: { grid: { color: "rgba(255,255,255,0.05)" } },
        x: { grid: { display: false } }
      }
    }
  });
}


function drawDemand(values) {
  if (demandChart) demandChart.destroy();

  demandChart = new Chart(document.getElementById("demandChart"), {
    type: "bar",
    data: {
      labels: ["2019", "2020", "2021", "2022", "2023"],
      datasets: [{
        data: values,
        backgroundColor: "#22c55e",
        borderRadius: 8
      }]
    },
    options: {
      plugins: { legend: { display: false } },
      scales: {
        y: { grid: { color: "rgba(255,255,255,0.05)" } },
        x: { grid: { display: false } }
      }
    }
  });
}


function reset() {
  location.reload();
}
