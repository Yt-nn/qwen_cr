from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import random

app = FastAPI(title="English Learning Game")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Vocabulary data organized by grade level (1-6)
vocabulary_data = {
    1: [
        {"word": "apple", "translation": "苹果", "example": "I eat an apple.", "emoji": "🍎"},
        {"word": "book", "translation": "书", "example": "This is my book.", "emoji": "📚"},
        {"word": "cat", "translation": "猫", "example": "The cat is cute.", "emoji": "🐱"},
        {"word": "dog", "translation": "狗", "example": "The dog runs fast.", "emoji": "🐶"},
        {"word": "egg", "translation": "鸡蛋", "example": "I have an egg.", "emoji": "🥚"},
        {"word": "fish", "translation": "鱼", "example": "The fish swims.", "emoji": "🐟"},
        {"word": "girl", "translation": "女孩", "example": "She is a girl.", "emoji": "👧"},
        {"word": "hat", "translation": "帽子", "example": "Wear your hat.", "emoji": "👒"},
        {"word": "ice", "translation": "冰", "example": "The ice is cold.", "emoji": "🧊"},
        {"word": "juice", "translation": "果汁", "example": "I drink juice.", "emoji": "🧃"},
    ],
    2: [
        {"word": "animal", "translation": "动物", "example": "The zoo has many animals.", "emoji": "🦁"},
        {"word": "banana", "translation": "香蕉", "example": "Monkeys like bananas.", "emoji": "🍌"},
        {"word": "color", "translation": "颜色", "example": "What color is this?", "emoji": "🎨"},
        {"word": "doctor", "translation": "医生", "example": "The doctor helps people.", "emoji": "👨‍⚕️"},
        {"word": "elephant", "translation": "大象", "example": "The elephant is big.", "emoji": "🐘"},
        {"word": "flower", "translation": "花", "example": "The flower is beautiful.", "emoji": "🌸"},
        {"word": "garden", "translation": "花园", "example": "We play in the garden.", "emoji": "🏡"},
        {"word": "happy", "translation": "快乐的", "example": "I am happy today.", "emoji": "😊"},
        {"word": "island", "translation": "岛屿", "example": "They live on an island.", "emoji": "🏝️"},
        {"word": "jump", "translation": "跳跃", "example": "Can you jump high?", "emoji": "🦘"},
    ],
    3: [
        {"word": "beautiful", "translation": "美丽的", "example": "The sunset is beautiful.", "emoji": "🌅"},
        {"word": "computer", "translation": "电脑", "example": "I use a computer.", "emoji": "💻"},
        {"word": "delicious", "translation": "美味的", "example": "This cake is delicious.", "emoji": "🍰"},
        {"word": "elephant", "translation": "大象", "example": "Elephants never forget.", "emoji": "🐘"},
        {"word": "festival", "translation": "节日", "example": "Christmas is a festival.", "emoji": "🎄"},
        {"word": "giraffe", "translation": "长颈鹿", "example": "The giraffe has a long neck.", "emoji": "🦒"},
        {"word": "hospital", "translation": "医院", "example": "She works at the hospital.", "emoji": "🏥"},
        {"word": "important", "translation": "重要的", "example": "Education is important.", "emoji": "📚"},
        {"word": "kangaroo", "translation": "袋鼠", "example": "Kangaroos live in Australia.", "emoji": "🦘"},
        {"word": "library", "translation": "图书馆", "example": "We read books in the library.", "emoji": "📖"},
    ],
    4: [
        {"word": "adventure", "translation": "冒险", "example": "They went on an adventure.", "emoji": "🗺️"},
        {"word": "butterfly", "translation": "蝴蝶", "example": "The butterfly flies beautifully.", "emoji": "🦋"},
        {"word": "challenge", "translation": "挑战", "example": "This is a big challenge.", "emoji": "🏆"},
        {"word": "discover", "translation": "发现", "example": "We discover new things.", "emoji": "🔍"},
        {"word": "environment", "translation": "环境", "example": "Protect the environment.", "emoji": "🌍"},
        {"word": "fantastic", "translation": "极好的", "example": "You did a fantastic job!", "emoji": "⭐"},
        {"word": "geography", "translation": "地理", "example": "We study geography.", "emoji": "🌎"},
        {"word": "historical", "translation": "历史的", "example": "This is a historical place.", "emoji": "🏛️"},
        {"word": "incredible", "translation": "难以置信的", "example": "The view is incredible.", "emoji": "😲"},
        {"word": "journey", "translation": "旅程", "example": "Have a safe journey!", "emoji": "✈️"},
    ],
    5: [
        {"word": "achievement", "translation": "成就", "example": "Winning was a great achievement.", "emoji": "🏅"},
        {"word": "brilliant", "translation": "杰出的", "example": "She has a brilliant mind.", "emoji": "💡"},
        {"word": "communication", "translation": "交流", "example": "Good communication is key.", "emoji": "💬"},
        {"word": "determination", "translation": "决心", "example": "Success needs determination.", "emoji": "💪"},
        {"word": "education", "translation": "教育", "example": "Education changes lives.", "emoji": "🎓"},
        {"word": "friendship", "translation": "友谊", "example": "Friendship is precious.", "emoji": "🤝"},
        {"word": "generation", "translation": "一代", "example": "Each generation is different.", "emoji": "👨‍👩‍👧‍👦"},
        {"word": "imagination", "translation": "想象力", "example": "Use your imagination.", "emoji": "🎨"},
        {"word": "knowledge", "translation": "知识", "example": "Knowledge is power.", "emoji": "📚"},
        {"word": "leadership", "translation": "领导力", "example": "He shows great leadership.", "emoji": "👔"},
    ],
    6: [
        {"word": "accomplishment", "translation": "完成", "example": "Finishing the project was an accomplishment.", "emoji": "✅"},
        {"word": "beneficial", "translation": "有益的", "example": "Exercise is beneficial for health.", "emoji": "🏃"},
        {"word": "contribution", "translation": "贡献", "example": "Make a contribution to society.", "emoji": "🤲"},
        {"word": "development", "translation": "发展", "example": "Technology development is fast.", "emoji": "📈"},
        {"word": "encouragement", "translation": "鼓励", "example": "Thank you for your encouragement.", "emoji": "👏"},
        {"word": "foundation", "translation": "基础", "example": "Build a strong foundation.", "emoji": "🏗️"},
        {"word": "government", "translation": "政府", "example": "The government makes laws.", "emoji": "🏛️"},
        {"word": "independent", "translation": "独立的", "example": "Be independent and confident.", "emoji": "🦅"},
        {"word": "judgment", "translation": "判断", "example": "Use good judgment.", "emoji": "⚖️"},
        {"word": "kindergarten", "translation": "幼儿园", "example": "Children go to kindergarten.", "emoji": "🧒"},
    ],
}

class WordResponse(BaseModel):
    word: str
    translation: str
    example: str
    emoji: str
    grade: int

class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    correct_answer: str
    word_data: WordResponse

@app.get("/")
async def root():
    return {"message": "Welcome to English Learning Game API"}

@app.get("/api/words/{grade}", response_model=List[WordResponse])
async def get_words_by_grade(grade: int):
    if grade < 1 or grade > 6:
        raise HTTPException(status_code=400, detail="Grade must be between 1 and 6")
    
    words = vocabulary_data.get(grade, [])
    return [WordResponse(**word, grade=grade) for word in words]

@app.get("/api/quiz/{grade}", response_model=QuizQuestion)
async def get_quiz_question(grade: int):
    if grade < 1 or grade > 6:
        raise HTTPException(status_code=400, detail="Grade must be between 1 and 6")
    
    words = vocabulary_data.get(grade, [])
    if not words:
        raise HTTPException(status_code=404, detail="No words found for this grade")
    
    # Select a random word for the question
    correct_word = random.choice(words)
    
    # Get 3 other random words as options
    other_words = [w for w in words if w != correct_word]
    options_words = random.sample(other_words, min(3, len(other_words)))
    
    # Create options list with correct answer
    all_options = [correct_word] + options_words
    random.shuffle(all_options)
    
    options = [w["word"] for w in all_options]
    
    return QuizQuestion(
        question=f"Which word means '{correct_word['translation']}'?",
        options=options,
        correct_answer=correct_word["word"],
        word_data=WordResponse(**correct_word, grade=grade)
    )

@app.get("/api/all-grades")
async def get_all_grades():
    return {
        "grades": list(range(1, 7)),
        "total_words": sum(len(words) for words in vocabulary_data.values())
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
