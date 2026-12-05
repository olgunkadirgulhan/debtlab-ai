// Birinci-taraf ziyaret sayacı (çerezsiz, kişi bilgisi yok): sekme başına 1 kez api.getfenek.com/v/hit'e "debtlab" yollar (Fenek admin → Trafik).
// ?int=1 bu tarayıcıyı "iç kullanıcı" yapar ve sayılmaz; ?int=0 geri alır.
(function(){try{var q=location.search.match(/[?&]int=([01])/);if(q){q[1]==="1"?localStorage.setItem("fs_int","1"):localStorage.removeItem("fs_int")}if(localStorage.getItem("fs_int")||sessionStorage.getItem("fh"))return;sessionStorage.setItem("fh","1")}catch(e){}try{navigator.sendBeacon("https://api.getfenek.com/v/hit","debtlab")}catch(e){}})();
