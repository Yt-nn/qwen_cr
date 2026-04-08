const { createApp } = Vue;

const API_BASE_URL = 'http://localhost:8000/api';

createApp({
    data() {
        return {
            currentView: 'grade-selection',
            grades: [1, 2, 3, 4, 5, 6],
            selectedGrade: null,
            words: [],
            isQuizMode: false,
            quizData: {
                question: '',
                options: [],
                correct_answer: '',
                word_data: null
            },
            quizResult: null,
            score: 0,
            correctCount: 0,
            wrongCount: 0,
            showSuccess: false,
            gradeIcons: {
                1: '🍎',
                2: '📚',
                3: '🎨',
                4: '🌟',
                5: '🏆',
                6: '🎓'
            }
        };
    },
    methods: {
        getGradeIcon(grade) {
            return this.gradeIcons[grade] || '📖';
        },
        
        async selectGrade(grade) {
            this.selectedGrade = grade;
            this.currentView = 'learning';
            this.isQuizMode = false;
            this.quizResult = null;
            await this.loadWords();
        },
        
        async loadWords() {
            try {
                const response = await fetch(`${API_BASE_URL}/words/${this.selectedGrade}`);
                if (!response.ok) throw new Error('Failed to load words');
                this.words = await response.json();
            } catch (error) {
                console.error('Error loading words:', error);
                alert('加载单词失败，请检查后端服务是否运行');
            }
        },
        
        backToGrades() {
            this.currentView = 'grade-selection';
            this.selectedGrade = null;
            this.words = [];
            this.isQuizMode = false;
            this.quizResult = null;
            this.score = 0;
            this.correctCount = 0;
            this.wrongCount = 0;
        },
        
        setMode(mode) {
            this.isQuizMode = mode === 'quiz';
            this.quizResult = null;
            if (this.isQuizMode) {
                this.loadQuizQuestion();
            }
        },
        
        async loadQuizQuestion() {
            try {
                const response = await fetch(`${API_BASE_URL}/quiz/${this.selectedGrade}`);
                if (!response.ok) throw new Error('Failed to load quiz');
                this.quizData = await response.json();
                this.quizResult = null;
            } catch (error) {
                console.error('Error loading quiz:', error);
                alert('加载测验失败，请重试');
            }
        },
        
        speakWord(word) {
            if ('speechSynthesis' in window) {
                // Cancel any ongoing speech
                window.speechSynthesis.cancel();
                
                const utterance = new SpeechSynthesisUtterance(word);
                utterance.lang = 'en-US';
                utterance.rate = 0.8;
                utterance.pitch = 1.0;
                utterance.volume = 1.0;
                
                // Try to get a good English voice
                const voices = window.speechSynthesis.getVoices();
                const englishVoice = voices.find(voice => 
                    voice.lang.includes('en') && !voice.lang.includes('GB')
                ) || voices.find(voice => voice.lang.includes('en'));
                
                if (englishVoice) {
                    utterance.voice = englishVoice;
                }
                
                window.speechSynthesis.speak(utterance);
                
                // Show success animation
                this.showSuccessAnimation();
            } else {
                alert('您的浏览器不支持语音合成功能');
            }
        },
        
        showSuccessAnimation() {
            this.showSuccess = true;
            setTimeout(() => {
                this.showSuccess = false;
            }, 1000);
        },
        
        checkAnswer(selectedOption) {
            if (this.quizResult) return; // Prevent multiple clicks
            
            const isCorrect = selectedOption === this.quizData.correct_answer;
            
            this.quizResult = {
                correct: isCorrect,
                message: isCorrect ? '🎉 太棒了！正确！' : '😅 再试一次！',
                selectedOption: selectedOption
            };
            
            if (isCorrect) {
                this.score += 10;
                this.correctCount++;
                this.speakWord('Correct!');
                this.showSuccessAnimation();
            } else {
                this.wrongCount++;
                this.speakWord('Try again!');
            }
        },
        
        nextQuestion() {
            this.loadQuizQuestion();
        },
        
        getOptionClass(option) {
            if (!this.quizResult) return '';
            if (option === this.quizData.correct_answer) return 'correct';
            if (option === this.quizResult.selectedOption && !this.quizResult.correct) return 'incorrect';
            return '';
        }
    },
    
    mounted() {
        // Load voices when component mounts
        if ('speechSynthesis' in window) {
            window.speechSynthesis.getVoices();
        }
    }
}).mount('#app');
