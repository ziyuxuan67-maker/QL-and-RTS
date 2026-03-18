import math
import numpy as np
import pandas as pd
import random
import time
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
S = [0.5] * 44
num_vectors = 0
matrix = np.zeros((num_vectors, 44))
list1 = []
def generate_permutations(S):
    original_S = S.copy()
    permutations = []
    for i in range(len(S)):
        current_S = original_S.copy()
        current_S[i] = 1 - current_S[i]
        permutations.append(current_S)
    return permutations
SSS = []
SS = [1, 1, 1, 1, 0, 0, 0]
s0 = []
s1 = []
s2 = []
s3 = []
s4 = []
s5 = []
s6 = []
s7 = []
equal = []
unequal = []
copy_equal = []
copy_unequal = []
permutations = generate_permutations(SS)
for permutation in permutations:
    a, b, c, f, d, e, g = permutation
    equal = []
    unequal = []
    copy_equal = []
    copy_unequal = []
    S = [0.5] * 44
    for i in range(7):
        if permutation[i] == SS[i]:
                equal.append(i)
                copy_equal.append(i)
        else:
                unequal.append(i)
                copy_unequal.append(i)
    for i in range(6):
        if equal[i] == 0:
               equal[i] = 0
        elif equal[i] == 1:
               equal[i] = 1
        elif equal[i] == 2:
                equal[i] = 2
        elif equal[i] == 3:
                equal[i] = 3
        elif equal[i] == 4:
                equal[i] = 7
        elif equal[i] == 5:
                equal[i] = 8
        elif equal[i] == 6:
                equal[i] = 11
        else:
                equal[i] = 1

    if unequal[0] == 0:
        unequal[0] = 0
    elif unequal[0] == 1:
        unequal[0] = 1
    elif unequal[0] == 2:
        unequal[0] = 2
    elif unequal[0] == 3:
        unequal[0] = 3
    elif unequal[0] == 4:
        unequal[0] = 7
    elif unequal[0] == 5:
        unequal[0] = 8
    elif unequal[0] == 6:
        unequal[0] = 11
    else:
        unequal[0] = 1



    S[equal[0]] = permutation[copy_equal[0]]
    S[equal[1]] = permutation[copy_equal[1]]
    S[equal[2]] = permutation[copy_equal[2]]
    S[equal[3]] = permutation[copy_equal[3]]
    S[equal[4]] = permutation[copy_equal[4]]
    S[equal[5]] = permutation[copy_equal[5]]

    matrix = np.zeros((num_vectors, 44))
    list1 = []
    print(S)
    for i in range(44):
        if S[i] == 1 or S[i] == 0:
            list1.append(i)
    for itn in range(10):
                matrix = np.vstack((matrix, S))
                new_S = np.zeros(44)
                new_S[0] = S[0]
                new_S[1] = S[1]
                new_S[2] = S[2]
                new_S[3] = S[3]
                new_S[4] = (1 - S[32]) * S[34] * (1 - S[41])
                new_S[5] = S[11] * (1 - S[37] + S[37]) + (1 - S[11]) * (1 - S[37])
                new_S[6] = S[29]
                new_S[7] = S[19]
                new_S[8] = S[4] * S[11] * S[34] + (1 - S[4]) * (
                            S[11] * (1 - S[34]) + S[11] * S[34] + (1 - S[11]) * S[34])
                new_S[9] = (1 - S[4]) * S[31] * S[34] * S[40]
                new_S[10] = S[11]
                new_S[11] = (1 - S[10]) * (S[13] * S[15] + S[13] * (1 - S[15]) + (1 - S[13]) * S[15])
                new_S[12] = S[6]
                new_S[13] = (1 - S[17]) * (
                        S[41] * (S[0] * S[1] + (1 - S[0]) * (1 - S[1]) + S[0] * (1 - S[1]) + (1 - S[0]) * S[1]) + (
                        1 - S[41]) * (1 - S[0]) * (S[1] + (1 - S[1])) + (1 - S[41]) * S[0] * (1 - S[1]))
                new_S[14] = S[18]
                new_S[15] = S[12] * S[14] * (
                        S[21] * S[22] + (1 - S[21]) * (1 - S[22]) + (1 - S[21]) * S[22] + S[21] * (1 - S[22])) + S[21] * \
                            S[
                                22] * (S[12] * S[14] + (1 - S[12]) * (1 - S[14]) + (1 - S[12]) * S[14] + S[12] * (
                            1 - S[14]))

                new_S[16] = S[8] * S[5] * (1 - S[27]) * (S[26] * (1 - S[24]) + S[24] * (1 - S[26]) + S[24] * S[26])

                new_S[17] = S[21] * (
                        (1 - S[4]) * (1 - S[16]) * (1 - S[22]) * (1 - S[7]) + (1 - S[4]) * (1 - S[16]) * (1 - S[22]) *
                        S[
                            7] + (1 - S[4]) * (1 - S[16]) * S[22] * (1 - S[7]) + (1 - S[4]) * (1 - S[16]) * S[22] * S[
                            7] + (
                                1 - S[4]) * S[16] * (1 - S[22]) * (1 - S[7]) + (1 - S[4]) * S[16] * (1 - S[22]) * S[
                            7] + (1 - S[4]) * S[16] * S[22] * (1 - S[7]) + (1 - S[4]) * S[16] * S[22] * S[7] + S[4] * (
                                1 - S[16]) * (1 - S[22]) * (1 - S[7]) + S[4] * (1 - S[16]) * (1 - S[22]) * S[7] + S[
                            4] * (1 - S[16]) * S[22] * (1 - S[7]) + S[4] * (1 - S[16]) * S[22] * S[7] + S[4] * S[16] * (
                                1 - S[22]) * (1 - S[7]) + S[4] * S[16] * (1 - S[22]) * S[7] + S[4] * S[16] * S[22] * (
                                1 - S[7]) + S[4] * S[16] * S[22] * S[7]) + (1 - S[21]) * S[4] * (
                                    (1 - S[16]) * (1 - S[22]) * (1 - S[7]) + (1 - S[16]) * (1 - S[22]) * S[7] + (
                                    1 - S[16]) * S[22] * (1 - S[7]) + (1 - S[16]) * S[22] * S[7] + S[16] * (
                                            1 - S[22]) * (1 - S[7]) + S[16] * (1 - S[22]) * S[7] + S[16] * S[22] * (
                                            1 - S[7]) + S[16] * S[22] * S[7]) + (1 - S[21]) * (1 - S[4]) * (
                                    1 - S[16]) * (
                                    (1 - S[22]) * (1 - S[7]) + (1 - S[22]) * S[7] + S[22] * (1 - S[7]) + S[22] * S[
                                7]) + (
                                    1 - S[21]) * (1 - S[4]) * S[16] * (1 - S[22]) * (1 - S[7] + S[7]) + (1 - S[21]) * (
                                    1 - S[4]) * S[16] * S[22] * S[7]

                new_S[18] = S[29]
                new_S[19] = S[7] * (S[42] * (1 - S[2]) + S[42] * S[2] + (1 - S[42]) * (1 - S[2]))
                new_S[20] = (1 - S[11]) * (1 - S[34]) * (1 - S[41])
                new_S[21] = S[35]
                new_S[22] = S[23]
                new_S[23] = S[3]
                new_S[24] = S[17] * ((1 - S[34]) * S[11] + (1 - S[34]) * (1 - S[11]) + (1 - S[11]) * S[34])
                new_S[25] = S[11]
                new_S[26] = S[17] * (
                        S[34] * (
                            S[41] * S[29] + (1 - S[41]) * S[29] + (1 - S[41]) * (1 - S[29]) + S[41] * (1 - S[29])) + (
                                1 - S[34]) * (1 - S[41]) * (1 - S[29] + S[29]) + (1 - S[34]) * S[41] * (1 - S[29]))
                new_S[27] = S[33] * (1 - S[3]) * (1 - S[8])
                new_S[28] = S[38]
                new_S[29] = S[30] * S[28]
                new_S[30] = S[11]
                new_S[31] = S[3]
                new_S[32] = S[36]
                new_S[33] = (1 - S[3])
                new_S[34] = S[3]
                new_S[35] = S[3] * S[11]
                new_S[36] = S[19]
                new_S[37] = (1 - S[3]) * (1 - S[4])
                new_S[38] = S[3]
                new_S[39] = S[0]
                new_S[40] = S[32]
                new_S[41] = S[34] * S[3] * S[32]
                new_S[42] = S[43]
                new_S[43] = S[3]
                for j in range(len(list1)):
                    new_S[list1[j]] = S[list1[j]]
                S = new_S
    S[unequal[0]] = permutation[copy_unequal[0]]
    print(S)
    for itn in range(10):
                        new_S = np.zeros(44)
                        new_S[0] = S[0]
                        new_S[1] = S[1]
                        new_S[2] = S[2]
                        new_S[3] = S[3]
                        new_S[4] = (1 - S[32]) * S[34] * (1 - S[41])
                        new_S[5] = S[11] * (1 - S[37] + S[37]) + (1 - S[11]) * (1 - S[37])
                        new_S[6] = S[29]
                        new_S[7] = S[19]
                        new_S[8] = S[4] * S[11] * S[34] + (1 - S[4]) * (
                                    S[11] * (1 - S[34]) + S[11] * S[34] + (1 - S[11]) * S[34])
                        new_S[9] = (1 - S[4]) * S[31] * S[34] * S[40]
                        new_S[10] = S[11]
                        new_S[11] = (1 - S[10]) * (S[13] * S[15] + S[13] * (1 - S[15]) + (1 - S[13]) * S[15])
                        new_S[12] = S[6]
                        new_S[13] = (1 - S[17]) * (
                                S[41] * (
                                    S[0] * S[1] + (1 - S[0]) * (1 - S[1]) + S[0] * (1 - S[1]) + (1 - S[0]) * S[1]) + (
                                        1 - S[41]) * (1 - S[0]) * (S[1] + (1 - S[1])) + (1 - S[41]) * S[0] * (1 - S[1]))
                        new_S[14] = S[18]
                        new_S[15] = S[12] * S[14] * (
                                S[21] * S[22] + (1 - S[21]) * (1 - S[22]) + (1 - S[21]) * S[22] + S[21] * (1 - S[22])) + \
                                    S[21] * S[
                                        22] * (S[12] * S[14] + (1 - S[12]) * (1 - S[14]) + (1 - S[12]) * S[14] + S[
                            12] * (1 - S[14]))

                        new_S[16] = S[8] * S[5] * (1 - S[27]) * (
                                    S[26] * (1 - S[24]) + S[24] * (1 - S[26]) + S[24] * S[26])

                        new_S[17] = S[21] * (
                                (1 - S[4]) * (1 - S[16]) * (1 - S[22]) * (1 - S[7]) + (1 - S[4]) * (1 - S[16]) * (
                                    1 - S[22]) * S[
                                    7] + (1 - S[4]) * (1 - S[16]) * S[22] * (1 - S[7]) + (1 - S[4]) * (1 - S[16]) * S[
                                    22] * S[7] + (
                                        1 - S[4]) * S[16] * (1 - S[22]) * (1 - S[7]) + (1 - S[4]) * S[16] * (
                                            1 - S[22]) * S[
                                    7] + (1 - S[4]) * S[16] * S[22] * (1 - S[7]) + (1 - S[4]) * S[16] * S[22] * S[7] +
                                S[4] * (
                                        1 - S[16]) * (1 - S[22]) * (1 - S[7]) + S[4] * (1 - S[16]) * (1 - S[22]) * S[
                                    7] + S[
                                    4] * (1 - S[16]) * S[22] * (1 - S[7]) + S[4] * (1 - S[16]) * S[22] * S[7] + S[4] *
                                S[16] * (
                                        1 - S[22]) * (1 - S[7]) + S[4] * S[16] * (1 - S[22]) * S[7] + S[4] * S[16] * S[
                                    22] * (
                                        1 - S[7]) + S[4] * S[16] * S[22] * S[7]) + (1 - S[21]) * S[4] * (
                                            (1 - S[16]) * (1 - S[22]) * (1 - S[7]) + (1 - S[16]) * (1 - S[22]) * S[
                                        7] + (
                                                    1 - S[16]) * S[22] * (1 - S[7]) + (1 - S[16]) * S[22] * S[7] + S[
                                                16] * (
                                                    1 - S[22]) * (1 - S[7]) + S[16] * (1 - S[22]) * S[7] + S[16] * S[
                                                22] * (
                                                    1 - S[7]) + S[16] * S[22] * S[7]) + (1 - S[21]) * (1 - S[4]) * (
                                            1 - S[16]) * (
                                            (1 - S[22]) * (1 - S[7]) + (1 - S[22]) * S[7] + S[22] * (1 - S[7]) + S[22] *
                                            S[7]) + (
                                            1 - S[21]) * (1 - S[4]) * S[16] * (1 - S[22]) * (1 - S[7] + S[7]) + (
                                                1 - S[21]) * (
                                            1 - S[4]) * S[16] * S[22] * S[7]

                        new_S[18] = S[29]
                        new_S[19] = S[7] * (S[42] * (1 - S[2]) + S[42] * S[2] + (1 - S[42]) * (1 - S[2]))
                        new_S[20] = (1 - S[11]) * (1 - S[34]) * (1 - S[41])
                        new_S[21] = S[35]
                        new_S[22] = S[23]
                        new_S[23] = S[3]
                        new_S[24] = S[17] * ((1 - S[34]) * S[11] + (1 - S[34]) * (1 - S[11]) + (1 - S[11]) * S[34])
                        new_S[25] = S[11]
                        new_S[26] = S[17] * (
                                S[34] * (S[41] * S[29] + (1 - S[41]) * S[29] + (1 - S[41]) * (1 - S[29]) + S[41] * (
                                    1 - S[29])) + (
                                        1 - S[34]) * (1 - S[41]) * (1 - S[29] + S[29]) + (1 - S[34]) * S[41] * (
                                            1 - S[29]))
                        new_S[27] = S[33] * (1 - S[3]) * (1 - S[8])
                        new_S[28] = S[38]
                        new_S[29] = S[30] * S[28]
                        new_S[30] = S[11]
                        new_S[31] = S[3]
                        new_S[32] = S[36]
                        new_S[33] = (1 - S[3])
                        new_S[34] = S[3]
                        new_S[35] = S[3] * S[11]
                        new_S[36] = S[19]
                        new_S[37] = (1 - S[3]) * (1 - S[4])
                        new_S[38] = S[3]
                        new_S[39] = S[0]
                        new_S[40] = S[32]
                        new_S[41] = S[34] * S[3] * S[32]
                        new_S[42] = S[43]
                        new_S[43] = S[3]
                        s0.append(S[7])
                        s1.append(S[11])
                        s2.append(S[15])
                        s3.append(S[19])
                        for j in range(len(list1)):
                            new_S[list1[j]] = S[list1[j]]
                        S = new_S
    print(S)
    if S[0] == 1 and S[1] == 1 and S[2] == 1 and S[3] == 1 and S[4] == 1 and S[5] == 1 and S[6] == 0 and S[7] == 0 and \
            S[8] == 0 and S[9] == 0 and S[10] == 0 \
            and S[11] == 0 and S[12] == 0 and S[13] == 0 and S[14] == 0 and S[15] == 0 and S[16] == 0 and S[17] == 1 and \
            S[18] == 0 and S[19] == 0 and S[20] == 0 \
            and S[21] == 0 and S[22] == 1 and S[23] == 1 and S[24] == 1 and S[25] == 0 and S[26] == 1 and S[27] == 0 and \
            S[28] == 1 and S[29] == 0 and S[30] == 0 \
            and S[31] == 1 and S[32] == 0 and S[33] == 0 and S[34] == 1 and S[35] == 0 and S[36] == 0 and S[37] == 0 and \
            S[38] == 1 and S[39] == 1 and S[40] == 0 and S[41] == 0 and S[42] == 1 and S[43] == 1:
                    Hh = 0
    else:
                    Hh = 1
    SSS.append(Hh)

    h = np.zeros(44)
    for i in range(44):
            if 0 < S[i] < 1:
                    h[i] = -S[i] * math.log2(S[i]) - (1 - S[i]) * math.log2(1 - S[i])
            else:
                    h[i] = 0
    H = h.mean()


transposed_matrix = matrix


plt.figure(1)
custom_colors = ['#FFFFFF', '#F7EABB', '#F2DB96', '#E9CB98', '#E8BE74']
custom_cmap = ListedColormap(custom_colors)
fig, ax = plt.subplots()
im = ax.imshow(transposed_matrix, cmap=custom_cmap, aspect='auto')
cbar = plt.colorbar(im)
cbar.set_label('Value')
ax.set_xlabel('State')
ax.set_ylabel('Time-step')
ax.invert_yaxis()
'''plt.tight_layout(pad=0)'''
plt.savefig('plot.png', bbox_inches='tight', pad_inches=0, transparent=True)
plt.show()

plt.figure(2)
episodes_list=list(range(len(s0)))
plt.plot(episodes_list,s0, label='X8', color = 'red')
episodes_list=list(range(len(s1)))
plt.plot(episodes_list,s1, label='X12', color = 'green')
episodes_list=list(range(len(s2)))
plt.plot(episodes_list,s2, label='X16', color = 'yellow')
episodes_list=list(range(len(s3)))
plt.plot(episodes_list,s3, label='X20', color = 'pink')
print(episodes_list)
plt.legend(ncol=1, loc='upper right', fontsize=6)
plt.title('')
plt.xlabel('Time-steps')
plt.ylabel('Entropy')
plt.show()

