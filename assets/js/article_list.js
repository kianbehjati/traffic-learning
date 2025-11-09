var articles = document.querySelectorAll(".article-post")

articles.forEach(article => {
    article.addEventListener("click", () => {
        var articleId = article.getAttribute("article-id");
        window.location.href = `/article/${articleId}/`;
    });
})