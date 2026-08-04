// Load summary cards
async function loadSummary() {
    const res = await fetch("/api/summary");
    const data = await res.json();

    const cardsDiv = document.getElementById("summaryCards");
    cardsDiv.innerHTML = `
        <div class="card"><h3>${data.totals.total_posts || 0}</h3><p>Total Posts</p></div>
        <div class="card"><h3>${data.totals.total_likes || 0}</h3><p>Total Likes</p></div>
        <div class="card"><h3>${data.totals.total_comments || 0}</h3><p>Total Comments</p></div>
        <div class="card"><h3>${data.totals.total_shares || 0}</h3><p>Total Shares</p></div>
    `;
}

// Load follower growth chart
async function loadFollowerChart() {
    const res = await fetch("/api/accounts");
    const accounts = await res.json();

    const labels = accounts.map(a => a.recorded_date);
    const values = accounts.map(a => a.followers_count);

    new Chart(document.getElementById("followerChart"), {
        type: "line",
        data: {
            labels: labels,
            datasets: [{
                label: "Followers",
                data: values,
                borderColor: "#4a90d9",
                fill: false
            }]
        }
    });
}

// Load posts table + engagement chart
async function loadPosts() {
    const res = await fetch("/api/posts");
    const posts = await res.json();

    const tbody = document.querySelector("#postsTable tbody");
    tbody.innerHTML = "";
    posts.forEach(p => {
        const row = document.createElement("tr");
        row.innerHTML = `
            <td>${p.platform}</td>
            <td>${p.caption}</td>
            <td>${p.likes}</td>
            <td>${p.comments}</td>
            <td>${p.shares}</td>
            <td>${p.post_date}</td>
            <td><button onclick="deletePost(${p.id})">Delete</button></td>
        `;
        tbody.appendChild(row);
    });

    new Chart(document.getElementById("engagementChart"), {
        type: "bar",
        data: {
            labels: posts.map(p => p.caption),
            datasets: [{
                label: "Likes",
                data: posts.map(p => p.likes),
                backgroundColor: "#4a90d9"
            }]
        }
    });
}

async function deletePost(id) {
    await fetch(`/api/posts/${id}`, { method: "DELETE" });
    location.reload();
}

document.getElementById("postForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const newPost = {
        platform: document.getElementById("platform").value,
        caption: document.getElementById("caption").value,
        likes: document.getElementById("likes").value,
        comments: document.getElementById("comments").value,
        shares: document.getElementById("shares").value,
        post_date: document.getElementById("post_date").value
    };
    await fetch("/api/posts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(newPost)
    });
    location.reload();
});

loadSummary();
loadFollowerChart();
loadPosts();
