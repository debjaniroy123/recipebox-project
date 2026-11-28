// show today's date in the footer
// this runs after the page has loaded, so the footer already exists

document.addEventListener("DOMContentLoaded", function () {
    var place = document.getElementById("today");
    if (place) {
        var today = new Date();
        place.textContent = "Today is " + today.toDateString();
    }
});
