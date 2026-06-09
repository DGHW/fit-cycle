"""Generate all TTS audio files for the workout PWA using edge-tts."""
import asyncio
import os

OUTPUT_DIR = r"C:\Users\17356\WorkBuddy\2026-06-10-00-42-18\audio"
VOICE = "zh-CN-YunxiNeural"  # Male, clear, sporty feel

# All phrases needed by the app
PHRASES = {
    # Core commands
    "start_workout": "开始训练",
    "start": "开始",
    "done": "完成",
    "redo": "重做",
    "workout_done": "训练完成！",
    
    # Rhythm
    "up": "上",
    "down": "下",
    
    # Set numbers
    "set_1": "第1组",
    "set_2": "第2组",
    "set_3": "第3组",
    "set_4": "第4组",
    "set_5": "第5组",
    "set_6": "第6组",
    "set_7": "第7组",
    "set_8": "第8组",
    
    # Rest times
    "rest_30": "休息30秒",
    "rest_60": "休息60秒",
    "rest_90": "休息90秒",
    "rest_120": "休息120秒",
    "rest_150": "休息150秒",
    "rest_180": "休息180秒",
    
    # Exercise names
    "ex_chinup": "引体向上",
    "ex_bicep_curl": "二头弯举",
    "ex_hammer_curl": "锤式弯举",
    "ex_db_press": "哑铃卧推",
    "ex_incline_press": "上斜哑铃卧推",
    "ex_dips": "双杠臂屈伸",
    "ex_abs": "腹部训练",
    
    # Countdown numbers
    "num_1": "1",
    "num_2": "2",
    "num_3": "3",
    "num_4": "4",
    "num_5": "5",
    "num_6": "6",
    "num_7": "7",
    "num_8": "8",
    "num_9": "9",
    "num_10": "10",
    "num_11": "11",
    "num_12": "12",
    "num_13": "13",
    "num_14": "14",
    "num_15": "15",
    "num_16": "16",
    "num_17": "17",
    "num_18": "18",
    "num_19": "19",
    "num_20": "20",
}

async def generate_one(communicate, filename, text):
    filepath = os.path.join(OUTPUT_DIR, filename + ".mp3")
    if os.path.exists(filepath):
        print(f"  SKIP {filename} (exists)")
        return
    try:
        import edge_tts
        comm = edge_tts.Communicate(text, VOICE, rate="+10%")
        await comm.save(filepath)
        size = os.path.getsize(filepath)
        print(f"  OK   {filename}: '{text}' -> {size} bytes")
    except Exception as e:
        print(f"  FAIL {filename}: '{text}' -> {e}")

async def main():
    import edge_tts
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Generating {len(PHRASES)} audio files to {OUTPUT_DIR}")
    print(f"Voice: {VOICE}")
    print()
    
    # Generate in batches of 5 to avoid rate limiting
    items = list(PHRASES.items())
    batch_size = 5
    for i in range(0, len(items), batch_size):
        batch = items[i:i+batch_size]
        tasks = [generate_one(None, fname, text) for fname, text in batch]
        await asyncio.gather(*tasks)
        if i + batch_size < len(items):
            await asyncio.sleep(1)  # small delay between batches
    
    print(f"\nDone! Files saved to {OUTPUT_DIR}")

if __name__ == "__main__":
    asyncio.run(main())
