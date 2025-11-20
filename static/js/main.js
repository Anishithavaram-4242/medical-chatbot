$(document).ready(function () {
  symptoms = JSON.parse(symptoms);
  let input = $("#message-text");
  let sendBtn = $("#send");
  let startOverBtn = $("#start-over");
  let dataList = $("#symptoms-list");
  let chat = $("#conversation");

  // Handler for any input on the message input field
  input.on("input", function () {
    let insertedValue = $(this).val();
    $("#symptoms-list").empty();

    if (insertedValue.length > 1) {
      ssymptoms = $.fn.getSuggestedSymptoms(insertedValue);
      if (ssymptoms.length === 0) {
        $(".symptoms-list-container ").slideUp();
      } else {
        for (let i = 0; i < ssymptoms.length; i++) {
          var li = document.createElement("li");
          li.textContent = ssymptoms[i];
          dataList.append(li);
        }
        $(".symptoms-list-container ").slideDown();
      }
    } else {
      $(".symptoms-list-container ").slideUp();
    }
  });

  startOverBtn.on("click", function () {
    $.fn.startOver();
  });

  sendBtn.on("click", function () {
    $.fn.handleUserMessage();
  });

  // Handler for click on one of the suggested symptoms
  dataList.on("click", "li", function () {
    input.val($(this).text());
    $(".symptoms-list-container ").slideUp();
  });
  //todo: blur on input - does not work with suggestion item clicks

  input.on("blur", function () {
    $(".symptoms-list-container ").slideUp();
  });

  input.on("keypress", function (e) {
    if (e.which == 13) {
      $.fn.handleUserMessage();
    }
  });

  // Handler function for sending a message
  $.fn.handleUserMessage = function () {
    if (input.val().trim()) {
      $.fn.appendUserMessage();
      $.fn.getPredictedSymptom();
      input.val("");
      $(".symptoms-list-container").slideUp();
      // Auto-scroll to bottom
      setTimeout(function() {
        chat.animate({
          scrollTop: chat[0].scrollHeight
        }, 300);
      }, 100);
    }
  };

  $.fn.startOver = function () {
    $.fn.getPredictedSymptom(true);
    $("#conversation").empty();
    const text =
      "<i class='fas fa-heartbeat'></i> <strong>Welcome!</strong> I'm Meddy, your AI medical assistant. <br><br>I can help analyze your symptoms and provide preliminary disease predictions. <br><br><strong>How to use:</strong><ul style='margin: 10px 0; padding-left: 20px;'><li>Describe your symptoms one at a time</li><li>I'll recognize and confirm each symptom</li><li>When finished, type <strong>\"Done\"</strong> to get a prediction</li></ul><em>Note: The more symptoms you provide, the more accurate the prediction will be.</em><br><br><span style='color: #d32f2f;'><i class='fas fa-exclamation-triangle'></i> <strong>Disclaimer:</strong> This is not a substitute for professional medical advice. Always consult a healthcare professional for serious symptoms.</span>";
    $("#conversation").append(
      `<div class="row message-previous"><div class="col-sm-12 previous"></div></div><div class="row message-body"><div class="col-sm-12 message-main-receiver"><div class="receiver"><div class="message-text">${text}</div></div></div></div>`
    );
    input.val("");
    $(".symptoms-list-container").slideUp();
  };

  // Creates the newly sent message element
  $.fn.appendUserMessage = function () {
    var text = input.val();
    $("#conversation").append(
      `<div class="row message-body"><div class="col-sm-12 message-main-sender"><div class="sender"><div class="message-text">${text}</div></div></div></div>`
    );
  };

  $.fn.appendBotMessage = function (text) {
    $("#conversation").append(
      `<div class="row message-body"><div class="col-sm-12 message-main-receiver"><div class="receiver"><div class="message-text">${text}</div></div></div></div>`
    );
  };

  // Retreives prediction to show as bot message
  $.fn.getPredictedSymptom = function (again) {
    var text = input.val();
    if (again) text = "done";

    // Show loading indicator
    if (!again) {
      $.fn.appendBotMessage("<i class='fas fa-spinner fa-spin'></i> Analyzing...");
    }

    $.ajax({
      url: "/symptom",
      data: JSON.stringify({ sentence: text }),
      contentType: "application/json; charset=utf-8",
      dataType: "json",
      type: "POST",
      success: function (response) {
        console.log(response);
        if (!again) {
          // Remove loading message and add actual response
          $("#conversation .message-body:last-child").remove();
          $.fn.appendBotMessage(response);
        }
        // Auto-scroll to bottom
        chat.animate({
          scrollTop: chat[0].scrollHeight
        }, 300);
      },
      error: function (xhr, status, error) {
        console.log("Error:", error);
        if (!again) {
          $("#conversation .message-body:last-child").remove();
          $.fn.appendBotMessage("Sorry, I encountered an error. Please try again.");
        }
      },
    });
  };

  $.fn.getSuggestedSymptoms = function (val) {
    let suggestedSymptoms = [];
    $.each(symptoms, function (i, v) {
      if (v.includes(val)) {
        suggestedSymptoms.push(v);
      }
    });
    return suggestedSymptoms.slice(0, 3);
  };
});
