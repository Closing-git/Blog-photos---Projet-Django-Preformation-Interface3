window.addEventListener('mouseup',function(event){
    if(window.location.href != 'galerie'){
        var connect_for_like = document.getElementById('connect-for-like');
        var connect_for_comment = document.getElementById('connect-for-comment');
        var connect_for_comment2 = document.getElementById('connect-for-comment2');
        if(!(event.target.closest("#connect-for-like"))){
            connect_for_like.style.display = 'none';
        }
        if(!(event.target.closest("#connect-for-comment"))){
            connect_for_comment.style.display = 'none';
        }
        if(!(event.target.closest("#connect-for-comment2"))){
            connect_for_comment2.style.display = 'none';
        }
    }
});  

function menu_user() {
    var display_type = document.getElementById("user-menu");
    if (display_type.style.display === "block") {
        display_type.style.display = "none";
    }
    else {
        display_type.style.display = "block"
    }
    }


function display_articles_main() {
        var article_plus4 = document.getElementsByClassName("plus4");
        var plus_button = document.getElementById("plus-button");

        if (article_plus4[article_plus4.length-1].style.display == "block") {
            plus_button.style.display="none"
        }

        for (let n = 0; n<article_plus4.length; n++ ) {
            if (article_plus4[n].style.display == "") {
                article_plus4[n].style.display="block";
                article_plus4[n+1].style.display="block";
                article_plus4[n+2].style.display="block";
                article_plus4[n+3].style.display="block";
                break
                }
            
            }
    }

    
function display_photos_galerie() {
    var photo_gallery = document.getElementsByClassName("photo-gallery");
    var plus_button = document.getElementById("plus-button");

        if (photo_gallery[photo_gallery.length-1].style.display == "flex") {
            plus_button.style.display="none"
        }
    
    for (let n = 0; n<photo_gallery.length; n++ ) {
        if (photo_gallery[n].style.display == "") {
            photo_gallery[n].style.display="flex";
            photo_gallery[n+1].style.display="flex";
            photo_gallery[n+2].style.display="flex";
            photo_gallery[n+3].style.display="flex";
            break
            }
        
        }
}

function display_connect_for_like() {
    var display_connect_type = document.getElementById("connect-for-like");
    if (display_connect_type.style.display === "block") {
        display_connect_type.style.display = "none";
    }
    else {
        display_connect_type.style.display = "block"
    }
}

function display_connect_for_comment() {

    var display_connect_type = document.getElementById("connect-for-comment");
    if (display_connect_type.style.display === "block") {
        display_connect_type.style.display = "none";
    }
    else {
        display_connect_type.style.display = "block"
    }
    
        


}

function display_connect_for_comment2() {
    var display_connect_type = document.getElementById("connect-for-comment2");
    if (display_connect_type.style.display === "block") {
        display_connect_type.style.display = "none";
    }
    else {
        display_connect_type.style.display = "block"
    }
}

function display_comments() {
    var comment = document.getElementById("comments");
    var plus_button = document.getElementById("plus-button");
    var voir = document.getElementById("voir-les-commentaires");

    if (comment.style.display === "block") {
        comment.style.display = "none";
        plus_button.style.display= "block";
        voir.style.display = "block";
    }
    else {
        comment.style.display = "block";
        voir.style.display = "none";
        plus_button.style.display= "none";
    }
}
