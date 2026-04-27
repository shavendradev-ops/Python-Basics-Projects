import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from openpyxl import load_workbook
from sklearn.linear_model import LinearRegression

df = pd.read_csv(r'H:\excel\cyber_threats.csv')

file_path = r'H:\excel\cyber_threats_fixed.xlsx'
df.to_excel(file_path, index=False)

wb = load_workbook(file_path)
ws = wb.active

for col in ws.columns:
    max_length = 0
    col_letter = col[0].column_letter

    for cell in col:
        if cell.value:
            max_length = max(max_length, len(str(cell.value)))

    ws.column_dimensions[col_letter].width = max_length + 3

wb.save(file_path)

print(df)
model = LinearRegression()

X = df[['blocked_ips', 'scan_count', 'Avg threat_score']]
y = df['failed_logins']

model.fit(X, y)
pred = model.predict(X)

plt.style.use('dark_background')

fig, (ax1, ax2, ax3, ax4) = plt.subplots(1, 3, figsize=(22, 7))
ax1.plot(df.index, df['failed_logins'], marker='o', linewidth=2, label='Failed Logins', color='cyan')
ax1.plot(df.index, df['blocked_ips'], marker='s', linewidth=2, label='Blocked IPs', color='magenta')
ax1.plot(df.index, df['scan_count'], marker='^', linewidth=2, label='Scan Count', color='yellow')

ax1_threat = ax1.twinx()
ax1_threat.plot(df.index, df['Avg threat_score'], marker='x', linewidth=1, linestyle='--', label='Threat Score',)
ax1_threat.set_ylabel('Threat Score (0-100)', color='lime')

ax1.set_title('Cyber Metric Trends', fontsize=14)
ax1.set_xlabel('Record Index')
ax1.set_ylabel('Metric Values')
ax1.legend(loc='upper left')
ax1.grid(True, alpha=0.2, linestyle='--')

pie_data = [df['failed_logins'].sum(), df['blocked_ips'].sum(), df['scan_count'].sum(), df['Avg threat_score'].mean()]
pie_labels = ['Failed Logins', 'Blocked IPs', 'Scan Count', 'Avg Threat Score']
pie_colors = ['cyan', 'magenta', 'yellow','lime']
plt.style.use('dark_background')

ax2.pie(pie_data, labels=pie_labels, colors=pie_colors, autopct='%1.1f%%',
        startangle=140, shadow=True, explode = (0.1, 0.1, 0.1, 0.2))
ax2.set_title('Overall Threat & Score Distribution', fontsize=14)
ax2.axis('equal')

ax2.pie(pie_data, labels=pie_labels, colors=pie_colors,
        autopct='%1.1f%%', startangle=140,
        explode=(0.1, 0.1, 0.1, 0.2))
ax2.set_title('Distribution')
ax2.axis('equal')

ax3.scatter(df['blocked_ips'], y, color='cyan', label='Actual')

m, c = np.polyfit(df['blocked_ips'], y, 1)
ax3.plot(df['blocked_ips'], m * df['blocked_ips'] + c, color='red', label='Regression')

ax3.set_title('ML: Blocked IPs vs Failed Logins')
ax3.set_xlabel('Blocked IPs')
ax3.set_ylabel('Failed Logins')
ax3.legend()
ax3.grid(True)



plt.tight_layout()
plt.show()