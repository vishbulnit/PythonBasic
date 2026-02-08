
# Entry point to run the application

from app.engine import DataProcessor

def main():
    processor = DataProcessor()
    result = processor.process("Complex Signal")
    print(result)

if __name__ == "__main__":
    main()