const haiku = document.getElementById("haiku");
const image = document.getElementById("tree_image");
const api_img_url = "http://127.0.0.1:8000/get-image";
const api_poem_url = "http://127.0.0.:8000/get-poem"

async function get_tree() {
    try {
        const rp = await fetch(api_url);
        if(!rp.ok) {
            throw new Error(`Response Status: ${rp.status}`);
        }
        const result = await rp.json();
        image.src = result["webformatURL"];
    } catch (error) {
        console.error(error.message);
    }
}

async function get_poem() {
    
}

get_tree();