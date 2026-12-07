---
id: audio-loudness
title: Громкость видео (LUFS): как нормализовать бесплатно
seo_title: Нормализация громкости видео (LUFS) бесплатно
description: Что значит LUFS, какие целевые уровни действительно опубликованы и как бесплатно измерить и нормализовать звук видео в FFmpeg или Audacity.
order: 212
category: workflows
tags: LUFS|аудио|видео
tagkeys: loudness|audio|video
flow: Измерить>Выбрать цель>Проверить пики>Нормализовать>Измерить снова
glance: Цена=бесплатные инструменты|Единица=LUFS (интегральная)|Следите за=true peak и частотой дискретизации
anchors: нормализация громкости|что такое LUFS|ffmpeg loudnorm два прохода|слишком тихое видео
sources: ITU-R BS.1770 recommendation|https://www.itu.int/rec/R-REC-BS.1770;;EBU R 128 (2023)|https://tech.ebu.ch/docs/r/r128.pdf;;Apple Podcasts: audio requirements|https://podcasters.apple.com/support/893-audio-requirements;;Spotify: loudness normalization|https://support.spotify.com/us/artists/article/loudness-normalization/;;FFmpeg filters: loudnorm, ebur128|https://ffmpeg.org/ffmpeg-filters.html;;FFmpeg: streamcopy|https://ffmpeg.org/ffmpeg.html;;Audacity manual: Loudness Normalization|https://manual.audacityteam.org/man/loudness_normalization.html;;YouTube Help: recommended upload encoding|https://support.google.com/youtube/answer/1722171
related: free-ai-video-tools, ai-for-youtube-creators, screen-recording, text-to-speech, srt-subtitles, vertical-video
level: Начинающий
value: Проверенный измеритель громкости и расчёт усиления на стандартной библиотеке, плюс измеренный двухпроходный запуск FFmpeg, включая случаи, когда он молча меняет режим или частоту.
format: experiment
opening: number-from-a-source
date: 2027-02-01
publish_at: 2027-02-01T05:00
verified: 2026-12-05
code_test: run
approved: 2026-12-05 owner standing rule 2026-12-04: web articles publish when QA passes; translation reviewed by a separate AI agent (owner decision 2026-12-05 relayed by coordinating session: no native review)
---

Spotify сообщает, что воспроизводит треки на уровне [-14 LUFS](https://support.spotify.com/us/artists/article/loudness-normalization/); Apple рекомендует подкастерам держаться [около -16 LKFS](https://podcasters.apple.com/support/893-audio-requirements). Чтобы бесплатно нормализовать своё видео: измерьте его интегральную громкость, выберите цель, которую действительно публикует площадка назначения, дважды запустите фильтр `loudnorm` в FFmpeg (или Loudness Normalization в Audacity), не трогайте картинку и измерьте результат снова.

## LUFS простыми словами

LUFS означает «loudness units relative to full scale». Это число, показывающее, насколько громко **звучит** вся программа целиком, а не насколько высока её волна. В обычных файлах все значения отрицательные, и чем ближе к нулю, тем громче: -14 громче, чем -23. LKFS — это та же единица под другим названием.

Измерение определено в [ITU-R BS.1770](https://www.itu.int/rec/R-REC-BS.1770); на момент нашей проверки действующей была отмечена версия BS.1770-5. Вкратце: сигнал фильтруют так, чтобы он походил на то, как мы слышим, усредняют по коротким блокам, а очень тихие блоки отбрасывают, чтобы паузы не занижали число.

Три показателя легко перепутать:

- **Интегральная громкость (LUFS):** весь файл одним значением. Именно к ней относятся целевые уровни.
- **True peak (dBTP):** самый высокий уровень восстановленной волны, включая то, что происходит между отсчётами.
- **Sample peak (dBFS):** самый высокий сохранённый отсчёт. Он может быть ниже true peak.

## Какую цель выбрать?

Берите цифру, опубликованную тем, кто получает файл. Вот те, что нам удалось подтвердить на официальных страницах 2026-12-05:

| Кто опубликовал | Для чего | Громкость | Пик |
| --- | --- | --- | --- |
| [EBU R 128](https://tech.ebu.ch/docs/r/r128.pdf) | Вещательные программы | -23,0 LUFS | -1 dBTP в производстве |
| [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) | Звук подкастов | около -16 LKFS, ±1 дБ | true peak не выше -1 dB FS |
| [Spotify for Artists](https://support.spotify.com/us/artists/article/loudness-normalization/) | Музыкальные мастера и воспроизведение | -14 LUFS | true peak ниже -1 дБ; -2, если громче -14 |

**А YouTube, TikTok или Reels?** Мы не называем цифр. Проверенная нами [страница YouTube о кодировании при загрузке](https://support.google.com/youtube/answer/1722171) перечисляет аудиокодек, каналы, частоту дискретизации и битрейт, но не целевую громкость. Цифры для этих платформ, повторяемые в блогах, мы проверить не можем. Если клиент или площадка дали письменную цель, используйте её. Если никто не дал, выберите одно значение, применяйте его ко всем своим видео и сравнивайте на слух с видео, которые вам комфортны. Это ваш внутренний стиль, а не правило.

## Сначала измерьте, потом меняйте

Самый быстрый путь не требует установки. Наш [Video Checker](/ru/apps/video-checker/) читает видео- или аудиофайл в вашем браузере, не загружая его на сервер, и показывает интегральную громкость и sample peak. Знайте его ограничения:

- он только измеряет и не меняет файл;
- поле цели начинается с -14 как распространённого ориентира, а не правила, поэтому впишите свою;
- он показывает **sample peak**, а не true peak;
- он измеряет звук только до 15 минут и 500 МБ, после того как браузер передискретизирует его в 48 кГц.

С установленным FFmpeg эта команда выводит числа для следующего шага и не записывает файл:

```bash
ffmpeg -hide_banner -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -vn -f null -
```

Здесь -16 лишь пример цели. Замените его своим. В конце лога вы получите `input_i`, `input_tp`, `input_lra`, `input_thresh` и `target_offset`.

## Нормализация в FFmpeg в два прохода

В [документации loudnorm](https://ffmpeg.org/ffmpeg-filters.html) описаны одно- и двухпроходный режимы. Для готового файла используйте два прохода: передайте измеренные значения обратно.

```bash
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-21.57:measured_TP=-17.88:measured_LRA=8.20:measured_thresh=-31.57:offset=0.17:linear=true:print_format=summary" -c:v copy -c:a aac -b:a 192k -ar 48000 out.mp4
```

Подставляйте **свои** измеренные числа, а не эти. `-c:v copy` [копирует видеопоток](https://ffmpeg.org/ffmpeg.html) без перекодирования, поэтому обрабатывается только звук. `TP=-1.5` оставляет чуть больше запаса, чем -1; этот запас мы выбрали сами. Если вводите это в zsh с переменными оболочки, пишите `${VAR}` внутри кавычек, потому что `$VAR:l` там имеет особый смысл.

### Что произошло при нашем запуске

Мы создали 40-секундное тестовое видео с синтетическим тоном 997 Гц, уровень которого меняется каждые 10 секунд, и использовали FFmpeg 8.1.2. Эта команда создаёт его, так что вы можете повторить тест:

```bash
ffmpeg -f lavfi -i "testsrc2=size=640x360:rate=30:duration=40" -f lavfi -i "aevalsrc='if(lt(t,10),0.1,if(lt(t,20),0.18,if(lt(t,30),0.07,0.1)))*sin(2*PI*997*t)':s=48000:d=40" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 in.mp4
```

Это тон, а не речь, поэтому считайте результаты демонстрацией поведения. Каждый файл мы измерили командой выше (`input_i` и `input_tp`) и запускали второй проход по одному разу на цель, меняя только `I=`. Другая версия FFmpeg может дать чуть иные числа.

| Запуск | Указанный режим | Повторно измеренная громкость | Повторно измеренный true peak |
| --- | --- | --- | --- |
| До обработки | нет | -21,57 LUFS | -17,88 dBTP |
| Цель -16 | Linear | -15,97 LUFS | -12,31 dBTP |
| Цель -5 (намеренно крайняя) | Dynamic | -5,24 LUFS | -1,50 dBTP |

Два урока. Первый: читайте строку «Normalization Type». Документация говорит, что линейному режиму нужны все четыре измеренных значения, целевой диапазон громкости не ниже исходного и усиление, которое не поднимает true peak выше вашего предела; иначе он переходит в **динамический** режим, меняющий уровень во времени. Второй: динамический режим не попал точно в крайнюю цель: на выходе измерено -5,24 LUFS при цели -5, а true peak упёрся в предел -1,5. Всегда измеряйте выходной файл.

Мы также запустили один проход на -16 без `-ar 48000`: звук на выходе получился с частотой **96 000 Гц**. Документация объясняет, что динамический режим повышает частоту до 192 кГц для обнаружения истинных пиков, и советует явно задавать частоту на выходе.

## Или нормализуйте в Audacity

Если вам удобнее кнопки и вы работаете с аудиофайлом, [руководство Audacity](https://manual.audacityteam.org/man/loudness_normalization.html) указывает путь **Effect > Volume and Compression > Loudness Normalization** (названия меню на английском). Выберите воспринимаемую громкость и введите цель; по умолчанию стоит -23 LUFS. Обратите внимание на опцию «dual mono»: она включена по умолчанию и меняет способ измерения монодорожки, поэтому другой измеритель может расходиться примерно на 3 LU. Мы не запускали Audacity для этого руководства; этот абзац следует документации. Верните экспортированный звук в видео в своём редакторе.

## Проверьте арифметику на Python

Этому скрипту нужна только стандартная библиотека, FFmpeg не требуется. Он реализует измерение на 48 кГц, а затем спрашивает: если просто поднять громкость до цели, уложатся ли пики?

```python
import array, json, math, wave

RATE = 48000
# ITU-R BS.1770 K-weighting for 48 kHz: (b0, b1, b2, a1, a2)
SHELF = (1.53512485958697, -2.69169618940638, 1.19839281085285,
         -1.69065929318241, 0.73248077421585)
HIGHPASS = (1.0, -2.0, 1.0, -1.99004745483398, 0.99007225036621)

def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    x1 = x2 = y1 = y2 = 0.0
    out = []
    for v in x:
        y = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, y
        out.append(y)
    return out

def lk(power):
    return -0.691 + 10 * math.log10(power)

def lufs(channels):
    """Integrated loudness of 1 or 2 channels of floats at 48 kHz."""
    weighted = [biquad(biquad(c, SHELF), HIGHPASS) for c in channels]
    block, hop = int(0.4 * RATE), int(0.1 * RATE)
    powers = []
    for i in range(0, len(channels[0]) - block + 1, hop):
        p = sum(sum(v * v for v in c[i:i + block]) / block for c in weighted)
        if p > 0 and lk(p) > -70:          # absolute gate
            powers.append(p)
    if not powers:
        return None
    gate = lk(sum(powers) / len(powers)) - 10   # relative gate
    kept = [p for p in powers if lk(p) > gate]
    return lk(sum(kept) / len(kept))

def peak_db(channels):
    """Sample peak in dBFS (not true peak)."""
    top = max(abs(v) for c in channels for v in c)
    return 20 * math.log10(top) if top else float("-inf")  # pure silence

def plan(measured, peak, target, ceiling):
    """Plain gain needed, and whether peaks stay under the ceiling."""
    gain = target - measured
    return gain, peak + gain, peak + gain <= ceiling

def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnchannels()
        if w.getframerate() != RATE or w.getsampwidth() != 2 or n > 2:
            raise ValueError("need 48 kHz, 16-bit, mono or stereo WAV")
        data = array.array("h", w.readframes(w.getnframes()))  # little-endian host
    return [[v / 32768 for v in data[c::n]] for c in range(n)]

def tone(seconds, amp, freq=997):
    return [amp * math.sin(2 * math.pi * freq * i / RATE)
            for i in range(int(seconds * RATE))]

if __name__ == "__main__":
    quiet = tone(4, 0.05)
    clicky = list(quiet)
    clicky[1000] = 0.9                      # one loud click
    for name, ch in (("quiet tone", [quiet]), ("same + click", [clicky])):
        i, p = lufs([ch[0], ch[0]]), peak_db(ch)
        gain, new_peak, ok = plan(i, p, target=-16, ceiling=-1)
        print(f"{name}: {i:.1f} LUFS, peak {p:.1f} dBFS, gain {gain:+.1f} dB,"
              f" new peak {new_peak:.1f} dBFS, {'ok' if ok else 'TOO HIGH'}")

    assert abs(lufs([tone(4, 1.0)]) + 3.01) < 0.05
    a = lufs([quiet])
    assert abs(lufs([[v * 2 for v in quiet]]) - a - 6.02) < 0.05
    assert abs(lufs([quiet, quiet]) - a - 3.01) < 0.05
    assert abs(lufs([quiet + [0.0] * RATE * 4]) - a) < 0.2   # silence is gated
```

Сохраните как `loudness.py` и запустите `python3 loudness.py`. Наш запуск вывел:

```text
quiet tone: -26.0 LUFS, peak -26.0 dBFS, gain +10.0 dB, new peak -16.0 dBFS, ok
same + click: -26.0 LUFS, peak -0.9 dBFS, gain +10.0 dB, new peak 9.1 dBFS, TOO HIGH
```

Оба сигнала одинаково громкие, но один нельзя просто сделать громче: единственный щелчок уже близок к полной шкале. Усиление — это вычитание (цель минус измеренное), и каждый пик смещается на ту же величину. Если не помещается, нужно исправить щелчок, ограничить пики или согласиться на более низкую цель.

Чтобы измерить свой файл, экспортируйте WAV 48 кГц, 16 бит (`ffmpeg -i in.mp4 -vn -ar 48000 -ac 2 -c:a pcm_s16le a.wav`), затем вызовите `lufs(read_wav("a.wav"))`. На тестовом файле выше этот скрипт дал -21,44 LUFS, а фильтр FFmpeg `ebur128` показал -21,4 для оригинала в AAC. Для беззвучного файла `lufs` возвращает `None`. Чистый Python на длинных файлах работает медленно.

## Исправьте то, что нормализация не решает

- **Музыка заглушает голос.** Одно значение усиления двигает оба вместе. Сначала убавьте музыку в редакторе.
- **Один из говорящих намного тише.** Поправьте этот фрагмент или дорожку до нормализации всего файла.
- **Шум тоже растёт.** Делая тихую запись громче, вы настолько же усиливаете её шипение.
- **Запись с клиппингом.** Искажения, уже записанные в файл, там и останутся.

## Где пригодятся другие наши инструменты

[Script to Video Studio](/ru/apps/script-to-video-studio/) выравнивает созданную им ИИ-озвучку по **RMS** (цель -16 dBFS, пик не выше -1 dBFS). RMS — это не LUFS, поэтому при требованиях к громкости измерьте экспортированное видео. В [Vertical Clipper](/ru/apps/vertical-clipper/) нет регулятора громкости; сначала настройте уровень источника, а затем прочитайте, [как превратить горизонтальное видео в вертикальное](@guide:vertical-video).

Об остальных этапах читайте: [бесплатные ИИ-инструменты для видео](@guide:free-ai-video-tools), [ИИ для ютуберов](@guide:ai-for-youtube-creators), [как сделать субтитры SRT](@guide:srt-subtitles) и наш [чек-лист бесплатного рабочего процесса с ИИ](@res:free-workflow). Если в видео есть ИИ-голоса, посмотрите в [нашем раскрытии об ИИ-контенте](@page:ai), как мы помечаем свои.

## Для тех, кто хочет глубже

**Гейтинг.** Измеритель использует блоки по 400 мс с перекрытием 75 %. Блоки на уровне -70 LKFS и ниже отбрасываются, затем отбрасываются блоки более чем на 10 LU ниже оставшегося среднего. Поэтому последняя проверка в скрипте, добавляющая тишину, почти не меняет результат.

**Каналы.** Один и тот же моносигнал на двух каналах измеряется примерно на 3 LU выше, чем на одном. Определитесь, что вы измеряете, прежде чем сравнивать инструменты.

**Диапазон громкости.** LRA описывает, насколько меняется громкость. В нашем тесте постоянный тон с измеренным LRA 0,00 остался в динамическом режиме даже при цели -16, при всех переданных измеренных значениях и `linear=true`. Мы создали его командой `ffmpeg -f lavfi -i "sine=frequency=997:sample_rate=48000:duration=40" -ac 2 c.wav`. Если увидите такое, не считайте режим линейным: прочитайте сводку.

**Нормализация при воспроизведении — это не ваша нормализация.** Spotify заявляет, что применяет усиление во время воспроизведения и может ограничивать подъём тихого трека из-за запаса по пику. Другие сервисы могут вести себя иначе, и о непроверенных мы ничего не утверждаем.

**Ограничения скрипта.** Он обрабатывает один или два канала, только коэффициенты для 48 кГц, только sample peak и не сертифицирован по официальным тестовым сигналам сверх показанных проверок assert.

## Частые вопросы

### Громче всегда лучше?

Нет. Если сервис убавляет громкие файлы, лишняя громкость ничего не даёт, а сильное лимитирование может стоить качества.

### Нормализация по пику — это то же самое?

Нет. Она масштабирует по самому высокому пику. Два файла с равными пиками могут звучать с очень разной громкостью.

### Снижает ли нормализация качество видео?

С `-c:v copy` видео не перекодируется. Звук в нашей команде перекодируется в AAC, поэтому сохраните оригинал.

### Можно ли сделать это на телефоне?

Измерить можно в Video Checker в мобильном браузере, если он способен декодировать ваш файл. Путь через FFmpeg выше рассчитан на компьютер.

### Почему два измерителя расходятся?

Проверьте, какой файл читал каждый, true peak против sample peak, передискретизацию и обработку моно.
