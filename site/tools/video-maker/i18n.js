/* i18n for the video maker. en + vi complete; pt/de/fr fall back to en per key until translated
   (site session: fill STR.pt / STR.de / STR.fr, same keys). */
window.STR = {
 en:{title:"Free AI explainer video maker",lead:"Turn a topic into a short vertical explainer video. Everything runs in your browser: free, no sign-up, your text never leaves your device.",
  step1:"1. Topic",topic:"Topic",topicPh:"e.g. What is a token in AI?",step2:"2. Look",theme:"Style",format:"Format",f916:"Vertical 9:16 (Shorts/Reels)",f169:"Wide 16:9",
  step3:"3. Script",scriptHelp:"One scene per line. Optional title before a pipe: Title | spoken text. Start a line with # for a big number (e.g. # 90% | of tasks are automated).",
  draft:"Draft script for me",draftNote:"Offline outline helper (no AI call). Edit freely.",ai:"AI-write script",aiOff:"AI writing helper is not enabled yet.",
  step4:"4. Preview & export",play:"Play preview",stop:"Stop",voice:"Voice-over in preview (your device voice)",music:"Add soft music track to export",
  export:"Export video",exporting:"Recording… keep this tab open",done:"Done! Your video is ready.",download:"Download",share:"Share",
  expNote:"Export records in real time (about as long as the video). Browser voices cannot be recorded, so the file has captions + optional music; add your own voice in any editor/phone app.",
  unsupported:"Your browser cannot record video. Use a recent Chrome, Edge, Firefox or Safari.",
  scenes:"scenes",secs:"s",wm:"Made with AI Step Guide · aistepguide.com",
  ctaTitle:"Want more AI, step by step?",ctaSub:"Follow AI Step Guide",ctaBtn:"Like · Share · Subscribe",
  sample:"Try an example",privacy:"Processed locally in your browser. No upload, no account. Videos carry a small AI Step Guide watermark.",
  honest:"Free forever for you: no servers, no credits, no limits except your own device."},
 vi:{title:"Tạo video giải thích AI miễn phí",lead:"Biến một chủ đề thành video dọc ngắn. Mọi thứ chạy ngay trong trình duyệt: miễn phí, không cần đăng ký, nội dung không rời khỏi máy bạn.",
  step1:"1. Chủ đề",topic:"Chủ đề",topicPh:"vd: Token trong AI là gì?",step2:"2. Giao diện",theme:"Phong cách",format:"Khung hình",f916:"Dọc 9:16 (Shorts/Reels)",f169:"Ngang 16:9",
  step3:"3. Kịch bản",scriptHelp:"Mỗi dòng một cảnh. Tiêu đề (tuỳ chọn) trước dấu |: Tiêu đề | lời thoại. Dòng bắt đầu bằng # là con số lớn (vd: # 90% | công việc được tự động hoá).",
  draft:"Soạn nháp giúp tôi",draftNote:"Trợ lý dàn ý offline (không gọi AI). Sửa tự do.",ai:"AI viết kịch bản",aiOff:"Trợ lý AI viết kịch bản chưa được bật.",
  step4:"4. Xem thử & xuất video",play:"Xem thử",stop:"Dừng",voice:"Đọc giọng khi xem thử (giọng của thiết bị)",music:"Thêm nhạc nền nhẹ khi xuất",
  export:"Xuất video",exporting:"Đang ghi… giữ nguyên tab này",done:"Xong! Video đã sẵn sàng.",download:"Tải về",share:"Chia sẻ",
  expNote:"Xuất video ghi theo thời gian thực (bằng độ dài video). Trình duyệt không thu được giọng đọc, nên file có phụ đề + nhạc nền tuỳ chọn; hãy thêm giọng của bạn bằng app chỉnh sửa bất kỳ.",
  unsupported:"Trình duyệt chưa hỗ trợ ghi video. Hãy dùng Chrome, Edge, Firefox hoặc Safari bản mới.",
  scenes:"cảnh",secs:"giây",wm:"Tạo bằng AI Step Guide · aistepguide.com",
  ctaTitle:"Muốn học AI từng bước?",ctaSub:"Theo dõi AI Step Guide",ctaBtn:"Thích · Chia sẻ · Đăng ký",
  sample:"Thử ví dụ",privacy:"Xử lý ngay trên trình duyệt. Không tải lên, không tài khoản. Video có watermark nhỏ của AI Step Guide.",
  honest:"Miễn phí cho bạn: không máy chủ, không credit, chỉ giới hạn bởi thiết bị của bạn."},
 pt:{},de:{},fr:{}
};
/* Extra keys + offline draft templates for all 15 site languages (STR.pt/de/fr and es,id,hi,ja,ko,ru,tr,it,ar,th are supplied by static/vm-i18n-*.js). */
window.STR2={
 en:{sampleTopic:"What is a token in AI?",failed:"Could not record the video. Try again or use another browser.",hidden:"Recording stopped because the tab was hidden. Keep this tab visible and try again.",cvLabel:"Video preview"},
 vi:{sampleTopic:"Token trong AI là gì?",failed:"Không ghi được video. Hãy thử lại hoặc dùng trình duyệt khác.",hidden:"Đã dừng ghi vì tab bị ẩn. Hãy giữ tab hiển thị rồi thử lại.",cvLabel:"Xem trước video"},
 pt:{sampleTopic:"O que é um token em IA?",failed:"Não foi possível gravar o vídeo. Tente de novo ou use outro navegador.",hidden:"A gravação parou porque a aba ficou oculta. Mantenha a aba visível e tente de novo.",cvLabel:"Prévia do vídeo"},
 de:{sampleTopic:"Was ist ein Token in der KI?",failed:"Das Video konnte nicht aufgenommen werden. Versuche es erneut oder nutze einen anderen Browser.",hidden:"Die Aufnahme wurde gestoppt, weil der Tab verborgen war. Lass den Tab sichtbar und versuche es erneut.",cvLabel:"Videovorschau"},
 fr:{sampleTopic:"C'est quoi un token en IA ?",failed:"Impossible d'enregistrer la vidéo. Réessaie ou utilise un autre navigateur.",hidden:"L'enregistrement s'est arrêté car l'onglet était masqué. Garde l'onglet visible et réessaie.",cvLabel:"Aperçu de la vidéo"},
 es:{sampleTopic:"¿Qué es un token en IA?",failed:"No se pudo grabar el vídeo. Inténtalo de nuevo o usa otro navegador.",hidden:"La grabación se detuvo porque la pestaña quedó oculta. Mantén la pestaña visible e inténtalo de nuevo.",cvLabel:"Vista previa del vídeo"},
 id:{sampleTopic:"Apa itu token dalam AI?",failed:"Video tidak dapat direkam. Coba lagi atau gunakan peramban lain.",hidden:"Perekaman berhenti karena tab disembunyikan. Biarkan tab terlihat lalu coba lagi.",cvLabel:"Pratinjau video"},
 hi:{sampleTopic:"AI में टोकन क्या है?",failed:"वीडियो रिकॉर्ड नहीं हो सका। फिर कोशिश करें या दूसरा ब्राउज़र इस्तेमाल करें।",hidden:"टैब छिप जाने से रिकॉर्डिंग रुक गई। टैब को दिखता रखें और फिर कोशिश करें।",cvLabel:"वीडियो पूर्वावलोकन"},
 ja:{sampleTopic:"AIのトークンとは？",failed:"動画を録画できませんでした。もう一度試すか、別のブラウザを使ってください。",hidden:"タブが非表示になったため録画を停止しました。タブを表示したままもう一度お試しください。",cvLabel:"動画プレビュー"},
 ko:{sampleTopic:"AI에서 토큰이란?",failed:"동영상을 녹화하지 못했습니다. 다시 시도하거나 다른 브라우저를 사용하세요.",hidden:"탭이 숨겨져 녹화가 중지되었습니다. 탭을 보이게 둔 채 다시 시도하세요.",cvLabel:"동영상 미리보기"},
 ru:{sampleTopic:"Что такое токен в ИИ?",failed:"Не удалось записать видео. Повторите попытку или используйте другой браузер.",hidden:"Запись остановлена, так как вкладка была скрыта. Оставьте вкладку видимой и повторите.",cvLabel:"Предпросмотр видео"},
 tr:{sampleTopic:"Yapay zekâda token nedir?",failed:"Video kaydedilemedi. Tekrar dene veya başka bir tarayıcı kullan.",hidden:"Sekme gizlendiği için kayıt durdu. Sekmeyi görünür tut ve tekrar dene.",cvLabel:"Video önizleme"},
 it:{sampleTopic:"Cos'è un token nell'IA?",failed:"Impossibile registrare il video. Riprova o usa un altro browser.",hidden:"La registrazione si è interrotta perché la scheda era nascosta. Tieni la scheda visibile e riprova.",cvLabel:"Anteprima video"},
 ar:{sampleTopic:"ما هو الرمز (token) في الذكاء الاصطناعي؟",failed:"تعذّر تسجيل الفيديو. حاول مرة أخرى أو استخدم متصفحًا آخر.",hidden:"توقف التسجيل لأن التبويب كان مخفيًا. أبقِ التبويب ظاهرًا وحاول مجددًا.",cvLabel:"معاينة الفيديو"},
 th:{sampleTopic:"โทเค็นใน AI คืออะไร",failed:"บันทึกวิดีโอไม่สำเร็จ ลองอีกครั้งหรือใช้เบราว์เซอร์อื่น",hidden:"หยุดบันทึกเพราะแท็บถูกซ่อน โปรดเปิดแท็บค้างไว้แล้วลองอีกครั้ง",cvLabel:"ตัวอย่างวิดีโอ"}
};
window.TPL={
 en:["{t} | In 30 seconds","What is it? | {t} explained in plain words, no jargon.","# 3 | simple steps are all you need to get started.","Step 1 | Pick one small, real problem to try it on.","Step 2 | Write down what you want in one clear sentence.","Step 3 | Check the result, fix one thing, repeat.","Remember | Start small, learn by doing, share what you build."],
 vi:["{t} | Trong 30 giây","Là gì? | {t} giải thích đơn giản, không thuật ngữ.","# 3 | bước đơn giản là đủ để bắt đầu.","Bước 1 | Chọn một vấn đề nhỏ, có thật để thử.","Bước 2 | Viết điều bạn muốn trong một câu rõ ràng.","Bước 3 | Kiểm tra kết quả, sửa một điểm, lặp lại.","Ghi nhớ | Bắt đầu nhỏ, học bằng làm, chia sẻ thành quả."],
 pt:["{t} | Em 30 segundos","O que é? | {t} explicado em palavras simples, sem jargão.","# 3 | passos simples bastam para começar.","Passo 1 | Escolha um problema pequeno e real para testar.","Passo 2 | Escreva o que você quer em uma frase clara.","Passo 3 | Confira o resultado, ajuste um detalhe e repita.","Lembre-se | Comece pequeno, aprenda fazendo, compartilhe o que criar."],
 de:["{t} | In 30 Sekunden","Was ist das? | {t} einfach erklärt, ohne Fachchinesisch.","# 3 | einfache Schritte reichen für den Start.","Schritt 1 | Wähle ein kleines, echtes Problem zum Ausprobieren.","Schritt 2 | Schreibe in einem klaren Satz, was du willst.","Schritt 3 | Prüfe das Ergebnis, ändere eine Sache, wiederhole.","Merke | Klein anfangen, durch Tun lernen, Ergebnisse teilen."],
 fr:["{t} | En 30 secondes","C'est quoi ? | {t} expliqué simplement, sans jargon.","# 3 | étapes simples suffisent pour démarrer.","Étape 1 | Choisis un petit problème réel pour essayer.","Étape 2 | Écris ce que tu veux en une phrase claire.","Étape 3 | Vérifie le résultat, corrige un point, recommence.","À retenir | Commence petit, apprends en faisant, partage ce que tu crées."],
 es:["{t} | En 30 segundos","¿Qué es? | {t} explicado con palabras simples, sin jerga.","# 3 | pasos sencillos bastan para empezar.","Paso 1 | Elige un problema pequeño y real para probar.","Paso 2 | Escribe lo que quieres en una frase clara.","Paso 3 | Revisa el resultado, corrige algo y repite.","Recuerda | Empieza pequeño, aprende haciendo, comparte lo que crees."],
 id:["{t} | Dalam 30 detik","Apa itu? | {t} dijelaskan dengan kata sederhana, tanpa istilah rumit.","# 3 | langkah mudah cukup untuk memulai.","Langkah 1 | Pilih satu masalah kecil yang nyata untuk dicoba.","Langkah 2 | Tulis keinginanmu dalam satu kalimat jelas.","Langkah 3 | Periksa hasilnya, perbaiki satu hal, ulangi.","Ingat | Mulai dari yang kecil, belajar sambil praktik, bagikan karyamu."],
 hi:["{t} | 30 सेकंड में","यह क्या है? | {t} आसान शब्दों में, बिना कठिन शब्दों के।","# 3 | आसान कदम शुरू करने के लिए काफ़ी हैं।","कदम 1 | आज़माने के लिए एक छोटी, असली समस्या चुनें।","कदम 2 | जो चाहिए उसे एक साफ़ वाक्य में लिखें।","कदम 3 | नतीजा जाँचें, एक चीज़ सुधारें, दोहराएँ।","याद रखें | छोटा शुरू करें, करके सीखें, अपनी बनाई चीज़ साझा करें।"],
 ja:["{t} | 30秒で解説","とは？ | {t}を専門用語なしでやさしく説明します。","# 3 | つの簡単なステップで始められます。","ステップ1 | 試せる小さな実際の課題を1つ選ぶ。","ステップ2 | 望むことを1文ではっきり書く。","ステップ3 | 結果を確認し、1点直して繰り返す。","覚えておこう | 小さく始め、やって学び、作ったものを共有しよう。"],
 ko:["{t} | 30초 설명","무엇일까요? | {t}을(를) 어려운 용어 없이 쉽게 설명합니다.","# 3 | 가지 간단한 단계면 시작하기에 충분합니다.","1단계 | 시험해 볼 작고 실제적인 문제를 하나 고르세요.","2단계 | 원하는 것을 한 문장으로 분명히 적으세요.","3단계 | 결과를 확인하고 한 가지를 고친 뒤 반복하세요.","기억하세요 | 작게 시작하고, 해보며 배우고, 만든 것을 공유하세요."],
 ru:["{t} | За 30 секунд","Что это? | {t} простыми словами, без жаргона.","# 3 | простых шага — этого достаточно для старта.","Шаг 1 | Выберите одну небольшую реальную задачу.","Шаг 2 | Опишите, чего хотите, одним ясным предложением.","Шаг 3 | Проверьте результат, поправьте одну вещь, повторите.","Запомните | Начинайте с малого, учитесь на практике, делитесь результатом."],
 tr:["{t} | 30 saniyede","Nedir? | {t} sade sözlerle, jargon olmadan anlatılıyor.","# 3 | basit adım başlamak için yeterli.","Adım 1 | Denemek için küçük ve gerçek bir sorun seç.","Adım 2 | Ne istediğini tek net cümleyle yaz.","Adım 3 | Sonucu kontrol et, bir şeyi düzelt, tekrarla.","Unutma | Küçük başla, yaparak öğren, ortaya çıkardığını paylaş."],
 it:["{t} | In 30 secondi","Cos'è? | {t} spiegato con parole semplici, senza gergo.","# 3 | semplici passi bastano per iniziare.","Passo 1 | Scegli un problema piccolo e reale da provare.","Passo 2 | Scrivi ciò che vuoi in una frase chiara.","Passo 3 | Controlla il risultato, correggi un dettaglio, ripeti.","Ricorda | Inizia in piccolo, impara facendo, condividi ciò che crei."],
 ar:["{t} | في 30 ثانية","ما هو؟ | شرح {t} بكلمات بسيطة وبلا مصطلحات معقدة.","# 3 | خطوات بسيطة تكفي للبدء.","الخطوة 1 | اختر مشكلة صغيرة وحقيقية لتجربتها.","الخطوة 2 | اكتب ما تريده في جملة واحدة واضحة.","الخطوة 3 | افحص النتيجة وعدّل شيئًا واحدًا وكرّر.","تذكّر | ابدأ صغيرًا وتعلّم بالممارسة وشارك ما تصنعه."],
 th:["{t} | ใน 30 วินาที","คืออะไร? | อธิบาย {t} ด้วยคำง่าย ๆ ไม่ใช้ศัพท์ยาก","# 3 | ขั้นตอนง่าย ๆ ก็พอเริ่มต้นได้","ขั้นที่ 1 | เลือกปัญหาเล็ก ๆ ที่เป็นจริงมาลองใช้","ขั้นที่ 2 | เขียนสิ่งที่ต้องการเป็นประโยคเดียวให้ชัด","ขั้นที่ 3 | ตรวจผลลัพธ์ แก้ทีละจุด แล้วทำซ้ำ","จำไว้ | เริ่มจากเล็ก เรียนรู้ด้วยการลงมือ แชร์ผลงานของคุณ"]
};
window.SPEECH={en:"en-US",vi:"vi-VN",pt:"pt-BR",de:"de-DE",fr:"fr-FR",es:"es-ES",id:"id-ID",hi:"hi-IN",ja:"ja-JP",ko:"ko-KR",ru:"ru-RU",tr:"tr-TR",it:"it-IT",ar:"ar-SA",th:"th-TH"};
window.LANGS=Object.keys(window.SPEECH);
window.t=function(k){var l=window.LANG||"en";return (STR[l]&&STR[l][k])||(STR2[l]&&STR2[l][k])||STR.en[k]||STR2.en[k]||k;};
