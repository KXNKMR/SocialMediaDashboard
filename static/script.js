// ==========================================
// Load summary cards
// ==========================================

function loadSummary() {

    fetch("/api/summary")

        .then(function (res) {
            return res.json();
        })

        .then(function (data) {

            var cardsDiv = document.getElementById("summaryCards");

            cardsDiv.innerHTML = `
                <div class="card"><h3>${data.totals.total_posts || 0}</h3><p>Total Posts</p></div>
                <div class="card"><h3>${data.totals.total_likes || 0}</h3><p>Total Likes</p></div>
                <div class="card"><h3>${data.totals.total_comments || 0}</h3><p>Total Comments</p></div>
                <div class="card"><h3>${data.totals.total_shares || 0}</h3><p>Total Shares</p></div>
            `;
        })

        .catch(function (err) {
            console.log("Summary Load Error :", err);
        });
}


// ==========================================
// Load follower growth chart
// ==========================================

function loadFollowerChart() {

    fetch("/api/accounts")

        .then(function (res) {
            return res.json();
        })

        .then(function (accounts) {

            var labels = accounts.map(function (a) {
                return a.recorded_date;
            });

            var values = accounts.map(function (a) {
                return a.followers_count;
            });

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
        })

        .catch(function (err) {
            console.log("Follower Chart Load Error :", err);
        });
}


// ==========================================
// Load posts table + engagement chart
// ==========================================

function loadPosts() {

    fetch("/api/posts")

        .then(function (res) {
            return res.json();
        })

        .then(function (posts) {

            var tbody = document.querySelector("#postsTable tbody");
            tbody.innerHTML = "";

            posts.forEach(function (p) {

                var row = document.createElement("tr");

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
                    labels: posts.map(function (p) {
                        return p.caption;
                    }),
                    datasets: [{
                        label: "Likes",
                        data: posts.map(function (p) {
                            return p.likes;
                        }),
                        backgroundColor: "#4a90d9"
                    }]
                }
            });
        })

        .catch(function (err) {
            console.log("Posts Load Error :", err);
        });
}


// ==========================================
// Delete Post
// ==========================================

function deletePost(id) {

    fetch(`/api/posts/${id}`, { method: "DELETE" })

        .then(function () {
            location.reload();
        })

        .catch(function (err) {
            console.log("Delete Post Error :", err);
        });
}


// ==========================================
// Add Post (form submit)
// ==========================================

document.getElementById("postForm").addEventListener("submit", function (e) {

    e.preventDefault();

    var newPost = {
        platform: document.getElementById("platform").value,
        caption: document.getElementById("caption").value,
        likes: document.getElementById("likes").value,
        comments: document.getElementById("comments").value,
        shares: document.getElementById("shares").value,
        post_date: document.getElementById("post_date").value
    };

    fetch("/api/posts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(newPost)
    })

        .then(function () {
            location.reload();
        })

        .catch(function (err) {
            console.log("Add Post Error :", err);
        });
});


loadSummary();
loadFollowerChart();
loadPosts();
