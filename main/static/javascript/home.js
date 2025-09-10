console.log("this is home.js");
document.addEventListener("DOMContentLoaded", function() {
    const nameSearch = document.querySelector(".input-search");
    const tags = document.querySelectorAll(".tag");
    const posts = document.querySelectorAll(".post");

    const filterPosts = () => {
        const searchword = nameSearch.value.toLowerCase();
        console.log(searchword);
        posts.forEach((post) =>{
            // console.log(post);
            const post_name = post.getAttribute("data-name").toLowerCase();
            const name_match = post_name.includes(searchword);
            if(name_match){
                console.log("match");
                post.style.display = "";
            } else {
                console.log("no match");
                post.style.display = "none";    
            }

            
        })
    }
    // tags.forEach(function(tag){
    //     tag.addEventListener("click", function(){
    //         const selectedTag = this.getAttribute("data-tag");
    //         posts.forEach(function(post){
    //             const projectTags = post.getAttribute("data-tags");
    //             if (projectTags.includes(selectedTag)){
    //                 post.style.display = ""; 
    //             }else{
    //                 post.style.display = "none";
    //             }
    //         })
    //     })
    // })
    nameSearch.addEventListener("keyup", filterPosts);
});