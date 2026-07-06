function checkLink() {

    let link = document.getElementById("link").value.toLowerCase();

    let spamWords = [
        "free",
        "gift",
        "winner",
        "bonus",
        "cash",
        "click",
        "offer",
        "prize",
        "money"
    ];

    let spam = false;

    for (let word of spamWords) {
        if (link.includes(word)) {
            spam = true;
            break;
        }
    }

    let result = document.getElementById("result");

    if (spam) {
        result.innerHTML = "🚨 SPAM LINK";
        result.style.color = "red";
    } else {
        result.innerHTML = "✅ SAFE LINK";
        result.style.color = "lime";
    }
}