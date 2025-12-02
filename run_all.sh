#!/bin/bash

echo "=== ЗАПУСК ПОЛНОГО АНАЛИЗА УМНОЖЕНИЯ МАТРИЦ ==="
echo ""

# 1. Сборка C++ программы
echo "1. СБОРКА C++ ПРОГРАММЫ..."
cd build
cmake ..
make
if [ $? -ne 0 ]; then
    echo "Ошибка сборки!"
    exit 1
fi

# 2. Запуск C++ программы
echo ""
echo "2. ЗАПУСК C++ ПРОГРАММЫ..."
./bin/matrix_multiply

# 3. Копирование результатов в python директорию
echo ""
echo "3. КОПИРОВАНИЕ РЕЗУЛЬТАТОВ..."
cp performance_data.csv ../python/
cp asymptotic_data.csv ../python/
cp report.html ../python/

# 4. Запуск Python анализа
echo ""
echo "4. ЗАПУСК PYTHON АНАЛИЗА..."
cd ../python

# Проверка наличия виртуального окружения
if [ ! -d "venv" ]; then
    echo "Создание виртуального окружения..."
    python3 -m venv venv
    source venv/bin/activate
    pip install numpy matplotlib
else
    source venv/bin/activate
fi

echo "Запуск визуализации..."
python3 full_visualization.py

# 5. Создание обновленного HTML отчета
echo ""
echo "5. СОЗДАНИЕ ОБНОВЛЕННОГО HTML ОТЧЕТА..."
python3 -c "
import json
import csv

# Загрузка данных
with open('asymptotic_data.csv', 'r') as f:
    reader = csv.DictReader(f)
    asymp_data = list(reader)

with open('performance_data.csv', 'r') as f:
    reader = csv.DictReader(f)
    perf_data = list(reader)

# Генерация HTML
html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset=\"UTF-8\">
    <title>Анализ умножения матриц</title>
    <script src=\"https://cdn.plot.ly/plotly-latest.min.js\"></script>
    <script src=\"https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js\"></script>
    <style>
        body { font-family: Arial; margin: 40px; }
        .section { margin: 30px 0; padding: 20px; background: #f5f5f5; }
        .plot { width: 100%; height: 400px; margin: 20px 0; }
        table { width: 100%; border-collapse: collapse; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: center; }
        th { background: #4CAF50; color: white; }
    </style>
</head>
<body>
    <h1>Анализ алгоритмов умножения матриц</h1>
    
    <div class=\"section\">
        <h2>Три метода умножения:</h2>
        <div style=\"display: flex; gap: 20px;\">
            <div style=\"flex: 1; background: #e3f2fd; padding: 15px;\">
                <h3>1. C++ Стандартный</h3>
                <p><strong>Уравнение сложности:</strong><br>
                \(T(n) = 2n^3 + O(n^2)\)</p>
                <p><strong>Асимптотика:</strong> \(O(n^3)\)</p>
            </div>
            <div style=\"flex: 1; background: #f3e5f5; padding: 15px;\">
                <h3>2. C++ Штрассен</h3>
                <p><strong>Уравнение сложности:</strong><br>
                \(T(n) = 7T(n/2) + O(n^2)\)</p>
                <p><strong>Асимптотика:</strong> \(O(n^{\log_2 7}) \approx O(n^{2.807})\)</p>
            </div>
            <div style=\"flex: 1; background: #e8f5e8; padding: 15px;\">
                <h3>3. Python NumPy</h3>
                <p><strong>Уравнение сложности:</strong><br>
                \(T(n) = O(n^3) + \text{оптимизации BLAS}\)</p>
                <p><strong>Асимптотика:</strong> \(O(n^3)\)</p>
            </div>
        </div>
    </div>

    <div class=\"section\">
        <h2>График 1: Асимптотическая сложность</h2>
        <div id=\"plot1\" class=\"plot\"></div>
    </div>

    <div class=\"section\">
        <h2>График 2: Отношение сложностей</h2>
        <div id=\"plot2\" class=\"plot\"></div>
    </div>

    <div class=\"section\">
        <h2>График 3: Сравнение времени выполнения</h2>
        <div id=\"plot3\" class=\"plot\"></div>
    </div>

    <div class=\"section\">
        <h2>Таблица сравнения производительности</h2>
        <table id=\"performanceTable\">
            <thead>
                <tr>
                    <th>Размер</th>
                    <th>C++ Стандартный</th>
                    <th>C++ Штрассен</th>
                    <th>Теор. отношение</th>
                    <th>Экономия, %</th>
                </tr>
            </thead>
            <tbody>
'''

# Добавление строк таблицы
for row in perf_data[:5]:  # Первые 5 строк
    html += f'''                <tr>
                    <td>{row['size']}x{row['size']}</td>
                    <td>{float(row['standard_time']):.4f} сек</td>
                    <td>{float(row['strassen_time']):.4f} сек</td>
                    <td>{float(row['theoretical_ratio']):.2f}</td>
                    <td>{(1 - 1/float(row['theoretical_ratio']))*100:.1f}%</td>
                </tr>
'''

html += '''            </tbody>
        </table>
    </div>

    <div class=\"section\">
        <h2>Выводы</h2>
        <ul>
            <li>Алгоритм Штрассена имеет лучшую асимптотику (\(O(n^{2.807})\) vs \(O(n^3)\))</li>
            <li>На практике NumPy быстрее благодаря оптимизациям BLAS</li>
            <li>Преимущество Штрассена заметно для матриц > 512x512</li>
            <li>Для малых матриц стандартный алгоритм эффективнее</li>
        </ul>
    </div>

    <script>
        // Данные для графиков
        const nValues = ''' + str([int(row['n']) for row in asymp_data]) + ''';
        const stdOps = ''' + str([float(row['standard_ops']) for row in asymp_data]) + ''';
        const strOps = ''' + str([float(row['strassen_ops']) for row in asymp_data]) + ''';
        const ratios = ''' + str([float(row['ratio']) for row in asymp_data]) + ''';

        const perfSizes = ''' + str([int(row['size']) for row in perf_data]) + ''';
        const stdTimes = ''' + str([float(row['standard_time']) for row in perf_data]) + ''';
        const strTimes = ''' + str([float(row['strassen_time']) for row in perf_data]) + ''';

        // График 1: Асимптотическая сложность
        Plotly.newPlot('plot1', [
            {x: nValues, y: stdOps, type: 'scatter', name: 'Стандартный O(n³)', line: {color: 'blue'}},
            {x: nValues, y: strOps, type: 'scatter', name: 'Штрассен O(n²·⁸⁰⁷)', line: {color: 'red'}}
        ], {
            title: 'Теоретическая сложность',
            xaxis: {title: 'Размер матрицы (n)', type: 'log'},
            yaxis: {title: 'Операции', type: 'log'}
        });

        // График 2: Отношение сложностей
        Plotly.newPlot('plot2', [{
            x: nValues, y: ratios, type: 'scatter',
            name: 'O(n³)/O(n²·⁸⁰⁷)', line: {color: 'green'}
        }], {
            title: 'Отношение вычислительных сложностей',
            xaxis: {title: 'Размер матрицы (n)'},
            yaxis: {title: 'Отношение операций'}
        });

        // График 3: Время выполнения
        Plotly.newPlot('plot3', [
            {x: perfSizes, y: stdTimes, type: 'bar', name: 'C++ Стандартный'},
            {x: perfSizes, y: strTimes, type: 'bar', name: 'C++ Штрассен'}
        ], {
            title: 'Время выполнения (секунды)',
            xaxis: {title: 'Размер матрицы'},
            yaxis: {title: 'Время (сек)', type: 'log'},
            barmode: 'group'
        });
    </script>
</body>
</html>'''

with open('report_enhanced.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('HTML отчет создан: report_enhanced.html')
"

# 6. Завершение
echo ""
echo "=== АНАЛИЗ ЗАВЕРШЕН ==="
echo ""
echo "РЕЗУЛЬТАТЫ ДОСТУПНЫ:"
echo "1. C++ программа: build/bin/matrix_multiply"
echo "2. HTML отчеты:"
echo "   - python/report_enhanced.html (полный отчет)"
echo "   - python/report.html (базовый отчет)"
echo "3. Визуализации:"
echo "   - python/full_comparison_visualization.png"
echo "   - python/static_*.png"
echo ""
echo "Чтобы открыть отчет в браузере:"
echo "cd ~/sem11/python"
echo "python3 -m http.server 8000"
echo "Затем откройте: http://localhost:8000/report_enhanced.html"