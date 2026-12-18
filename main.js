

let recognition;

function startRecording() {

    recognition = new webkitSpeechRecognition();

    recognition.continuous = true;
    recognition.interimResults = true;

    recognition.onresult = function(event) {

        let text = "";

        for (let i = 0; i < event.results.length; i++) {
            text += event.results[i][0].transcript + " ";
        }

        document.getElementById("speechResult").value = text;
    };

    recognition.start();
}

function stopRecording() {

    if (recognition) {
        recognition.stop();
    }
}
async function convertText() {

    const text = document.getElementById(
        "inputText"
    ).value;

    const lang = document.getElementById(
        "language"
    ).value;

    const formData = new FormData();

    formData.append("text", text);
    formData.append("lang", lang);

    const response = await fetch(
        "/text_to_speech",
        {
            method: "POST",
            body: formData
        }
    );

    const blob = await response.blob();

    document.getElementById(
        "audioPlayer"
    ).src = URL.createObjectURL(blob);
}