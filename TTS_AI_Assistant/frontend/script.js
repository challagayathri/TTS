async function generateSpeech() {

    const text = document.getElementById("text-input").value;

    const language = document.getElementById("language").value;

    if(text.trim() === ""){
        alert("Please enter some text");
        return;
    }

    await fetch("http://127.0.0.1:5000/speak", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            text: text,
            language: language
        })

    });

    const audioPlayer = document.getElementById("audio-player");

    const audioURL =
        "http://127.0.0.1:5000/audio?" + new Date().getTime();

    audioPlayer.src = audioURL;

    audioPlayer.play();

    document.getElementById("download-link").href = audioURL;
}