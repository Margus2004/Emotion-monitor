# Emotions evaluation
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch
import pandas as pd
#hikolnolbi
input_dates = pd.date_range('2025-01-01 08:00:00', periods=62, freq='12h').strftime('%d/%m')
input_data = pd.DataFrame(np.random.randint(0, high=11, size=(62, 22)), index=input_dates,
                          columns=['negative emotions', 'anxiety', 'guilt', 'sorrow', 'irritability',
                                   'anger', 'oppression', 'heart ache', 'grievance', 'despair',
                                   'regret', 'jealousy', 'loneliness', 'fear', 'dissapointment',
                                   'self pity', 'positive emotions', 'joy', 'love', 'inspiration',
                                   'interest', 'neutral emotions'])
dates = pd.date_range('2025-01-01', periods=31, freq='D').strftime('%d/%m')
entries = np.array(range(2, 64))/2


# data into percentage normalization
emo = input_data.iloc[:, [0, 16, 21]]/input_data.iloc[:, [0, 16, 21]].sum()
neg = input_data.iloc[:, 1:16]/input_data.iloc[:, 1:16].sum()
pos = input_data.iloc[:, 17:21]/input_data.iloc[:, 17:21].sum()

entries_int = np.array(entries, dtype=int)
day = len(np.unique(entries_int))

l = np.setdiff1d(np.where(entries_int==entries, entries_int, 0), 0)
del_dates = []
for j in range(len(l)-1):
    if (l[j+1]-l[j]) > 1:
        del_dates.append([j, int(l[j+1]-l[j])])


# changes of data function
def changes(data):
    change = [0, 0, 0]
    for i in range(len(entries)-1):
        if entries[i + 1] % 2 == 0.5 or entries[i + 1] % 2 == 1.5:
            if (data[i+1] - data[i]) > 0:
                change[2] += 1
            elif (data[i+1] - data[i]) < 0:
                change[0] += 1
            else:
                change[1] += 1
    return change


fig = plt.figure(figsize=(24, 37.5), dpi=225)
plt.subplots_adjust(hspace=0.3, wspace=0.3, left=0.07, right=0.93, bottom=0.04, top=0.96)


def stack_plotting(n, y, col_plot, tit, lab_plot):
    '''
    Plotting function (simple plots)

    Parameters:
    n (int): subplot number
    y (list or numpy array): y-axis values
    col_plot (string): colour of the main plot line
    tit (string): title of the subplot
    lab_plot (None, string or list of strings): labels of the plot line(s)

    Return
    None
    '''
    plt.subplot(4, 3, n)
    plt.xlim(1, max(entries_int)+1)
    plt.xticks(np.arange(1, max(entries_int)+1, 1.0), dates, fontsize=15)
    plt.ylim(0, 1)
    plt.yticks(fontsize=15)
    plt.stackplot(entries, y, colors=col_plot, labels=lab_plot)
    plt.grid(color = '#191970', linestyle = 'dashed', linewidth = 0.5)
    plt.title(tit, fontsize=16)
    plt.legend(loc='upper right')
    return None

colors = [['#FFD700', '#FF0000', '#00FF00', 'c'], ['r', 'y', 'g'], ['#8B008B', '#556B2F', '#00BFFF', '#ADFF2F', '#DC143C', '#483D8B', '#FF1493', '#708090', '#FF4500', '#2E8B57', '#FFA500', '#87CEEB', '#000080', '#A52A2A', '#FFB6C1']]
labs = [input_data.iloc[:, 17:21].columns, input_data.iloc[:, [0, 16, 21]].columns, input_data.iloc[:, 1:16].columns]
y_ax = [[input_data.iloc[:, i] for i in range(17, 21)], [input_data.iloc[:, i] for i in [0, 16, 21]], [input_data.iloc[:, i] for i in range(1, 16)]]
tits = ['Positive emotions', 'Emotions in general', 'Negative emotions']

for i in range(3):
    stack_plotting(i+4, y_ax[i], colors[i], tits[i], labs[i])


def plotting_pie(n, m, wid, rad, pct_dist, labs, tit):
    ax = plt.subplot(4, 3, n)
    y, w, t, h = [], [[] for i in range(m)], [[] for i in range(m)], [[] for i in range(m)]
    for i in range(m):
        y.append([changes(emo.iloc[:, i])[0], changes(emo.iloc[:, i])[2], changes(emo.iloc[:, i])[1]])
        w[i], t[i], h[i] = plt.pie(y[i], colors=['#00FFFF', 'g', '#d70087'], wedgeprops=dict(width=wid, edgecolor='w'), radius=rad[i], autopct='%1.1f%%', pctdistance=pct_dist[i], textprops={'fontsize': 14}, labels=['change down', 'no change', 'change up'] if i == 0 else None)
    bbox_props = dict(boxstyle="square,pad=0.3", fc="w", ec="k", lw=0.72)
    kw = dict(arrowprops=dict(arrowstyle="-"), bbox=bbox_props, zorder=2, va="center")
    for j, p in enumerate(w[i][1] for i in range(m)):
        ang = (p.theta2 - p.theta1) / 2. + p.theta1
        yy = p.r * np.sin(np.deg2rad(ang))
        xx = p.r * np.cos(np.deg2rad(ang))
        horizontalalignment = {-1: "right", 1: "left"}[int(np.sign(xx))]
        connectionstyle = f"angle,angleA=0,angleB={ang}"
        kw["arrowprops"].update({"connectionstyle": connectionstyle})
        ax.annotate(labs[j], xy=(xx, yy), xytext=(1.35 * np.sign(xx), 1.4 * yy), horizontalalignment=horizontalalignment, **kw)
    plt.title(tit, fontsize=16)


ms = [4, 3, 15]
wids = [0.22, 0.3, 0.05]
rads = [[1, 0.74, 0.48, 0.22], [1, 0.65, 0.3], [1-0.05*k-0.25*k/14 for k in range(15)]]
disis = [[0.9, 0.85, 0.77, 0.58], [0.85, 0.8, 0.6], [0.98, 0.97, 0.97, 0.958, 0.951, 0.948, 0.946, 0.944, 0.94, 0.94, 0.92, 0.895, 0.838, 0.8, 0.8]]
labels = [input_data.iloc[:, 17:21].columns, input_data.iloc[:, [0, 16, 21]].columns, input_data.iloc[:, 1:16].columns]
tits = ['Positive emotions changes percentage', 'Emotions changes percentage', 'Negative emotions changes percentage']

for i in range(3):
    plotting_pie(i+10, ms[i], wids[i], rads[i], disis[i], labels[i], tits[i])


# mean values calculation
mean_emo = input_data.iloc[:, [0, 16, 21]].mean()
mean_neg = input_data.iloc[:, 1:16].mean()
mean_pos = input_data.iloc[:, 17:21].mean()


ax3 = fig.add_subplot(5, 3, 7)
ax1 = fig.add_subplot(5, 3, 8)
ax2 = fig.add_subplot(5, 3, 9)
wedges, *_ = ax1.pie(mean_emo, colors=['r', 'g', 'y'], labels=['negative emotions', 'positive emotions', 'neutral emotions'], startangle = -90 * mean_emo[2] - 90*mean_emo[0], explode=[0.05, 0.1, 0], autopct='%1.1f%%', textprops={'fontsize': 14}, radius=1)
ax1.set_title('Emotions percentage', fontsize=16)
sym_labels = ['anxiety', 'guilt', 'sorrow', 'irritability', 'anger', 'oppression', 'heartache', 'grievance', 'despair', 'regret', 'jealousy', 'loneliness', 'fear', 'disappointment', 'self pity']
sym_colors = ['#8B008B', '#556B2F', '#00BFFF', '#ADFF2F', '#DC143C', '#483D8B', '#FF1493', '#708090', '#FF4500', '#2E8B57', '#FFA500', '#87CEEB', '#000080', '#A52A2A', '#FFB6C1']
bottom = 1
width = .2
for j, (height, label, color) in enumerate(reversed([*zip(mean_neg, sym_labels, sym_colors)])):
    bottom -= height
    bc = ax2.bar(0, height, width, bottom=bottom, color=color, label=label)
    ax2.bar_label(bc, labels=[f"{height:.0%}"], label_type='center')
ax2.set_title('Negative emotions percentage', fontsize=16)
ax2.legend()
ax2.axis('off')
ax2.set_xlim(- 2.5 * width, 2.5 * width)
pos_labels = ['joy', 'love', 'inspiration', 'interest']
pos_colors=['#FFD700', '#FF0000', '#00FF00', 'c']
for j, (height, label, color) in enumerate(reversed([*zip(mean_pos, pos_labels, pos_colors)])):
    bottom -= height
    bc = ax3.bar(0, height, width, bottom=bottom, color=color, label=label)
    ax3.bar_label(bc, labels=[f"{height:.0%}"], label_type='center')
ax3.set_title('Positive emotions percentage', fontsize=16)
ax3.legend(loc='upper left')
ax3.axis('off')
ax3.set_xlim(- 2.5 * width, 2.5 * width)
theta1, theta2 = wedges[0].theta1, wedges[0].theta2
center, r = wedges[0].center, wedges[0].r
x = r * np.cos(np.pi / 180 * theta2) + center[0]
y = r * np.sin(np.pi / 180 * theta2) + center[1]
con = ConnectionPatch(xyA=(-width / 2, sum(mean_neg)), coordsA=ax2.transData, xyB=(x, y), coordsB=ax1.transData)
con.set_color([0, 0, 0])
con.set_linewidth(4)
ax2.add_artist(con)
x = r * np.cos(np.pi / 180 * theta1) + center[0]
y = r * np.sin(np.pi / 180 * theta1) + center[1]
con = ConnectionPatch(xyA=(-width / 2, 1-sum(mean_neg)), coordsA=ax2.transData, xyB=(x, y), coordsB=ax1.transData)
con.set_color([0, 0, 0])
ax2.add_artist(con)
con.set_linewidth(4)
theta3, theta4 = wedges[1].theta1, wedges[1].theta2
centerr, rr = wedges[1].center, wedges[1].r
xx = rr * np.cos(np.pi / 180 * theta4) + centerr[0]
yy = rr * np.sin(np.pi / 180 * theta4) + centerr[1]
con = ConnectionPatch(xyA=(width / 2, -sum(mean_pos)), coordsA=ax3.transData, xyB=(xx, yy), coordsB=ax1.transData)
con.set_color([0, 0, 0])
ax3.add_artist(con)
con.set_linewidth(4)
xx = rr * np.cos(np.pi / 180 * theta3) + centerr[0]
yy = rr * np.sin(np.pi / 180 * theta3) + centerr[1]
con = ConnectionPatch(xyA=(width / 2, 1-sum(mean_pos)), coordsA=ax3.transData, xyB=(xx, yy), coordsB=ax1.transData)
con.set_color([0, 0, 0])
ax3.add_artist(con)
con.set_linewidth(4)


def plotting(n, y, y_n, col, tit):
    plt.subplot(4, 3, n)
    plt.xticks(np.arange(1, max(entries_int) + 2, 1.0), dates, fontsize=15)
    plt.yticks(fontsize=15)
    plt.ylim(0, 1)
    plt.xlim(1, max(entries_int) + 1)
    plt.plot(entries, y / y_n, c=col, lw=4)
    plt.title(tit, fontsize=16)
    plt.grid(color='#191970', linestyle='dashed', linewidth=0.5)


y_axis = [input_data.iloc[:, 17:21].sum(), input_data.iloc[:, [0, 16, 21]].sum(), input_data.iloc[:, 1:16].sum()]
y_amount = [40, 30, 140]
cols = ['#00FF00', '#FFD700', '#800080']
tits = ['Positive emotions intensity in %', 'All emotions intensity in %', 'Negative emotions intensity in %']

for i in range(3):
    plotting(i+1, y_axis[i], y_amount[i], cols[i], tits[i])


plt.savefig('image.png')
plt.show()