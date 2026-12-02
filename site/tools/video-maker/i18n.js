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
window.t=function(k){var l=window.LANG||"en";return (STR[l]&&STR[l][k])||STR.en[k]||k;};
