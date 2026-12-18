# CS5489 Final Exam 逐题考法与考点

全卷 **13 题，6 道四选一、7 道讨论题**。讨论题里的 **2 道代码题**要求计算函数参数、填写数值，并找出和修正代码错误。**Q9 是唯一考期中前内容的题**，其余 12 题来自期中后。老师两次点名 **Q9、Q12、Q13 要准备数学推导**。复习课没有给出各题分值。

## Q1 至 Q6　四选一

有些题要选**正确**陈述，有些要选**错误**陈述，每题只选一个。Q1–Q5 与主题的逐号对应按老师列举的顺序推定，Q6 是老师单独提到的最后一道单选。「复习时能做什么」给出具体练法，老师没有公开题干和选项。

| 题号 | 老师提到的范围 | 复习时能做什么 |
| --- | --- | --- |
| Q1 | 卷积神经网络（CNN）的结构 | 判断关于局部感受野、权重共享、步幅和池化的陈述。例如，同一个卷积核移到另一个位置时仍使用同一组权重。 |
| Q2 | 深层网络如何稳定、有效地训练，特别是正则化与归一化 | 能解释 Batch Normalization 如何用一个 mini-batch 的统计量调整激活值，也能辨别 Dropout、权重衰减各自起什么作用。 |
| Q3 | Transformer 的注意力机制 | 知道 Query 和 Key 算匹配程度，沿各 Key 做 softmax，再用权重对 Value 求和。能识别把 Q、K、V 作用写反的选项。 |
| Q4 | 无监督学习中的降维 | 以 PCA 为例，知道它保留方差最大的方向，主成分彼此正交。能判断投影之后维数、保留方差与重建误差如何变化。 |
| Q5 | 无监督学习中的聚类 | 能区别 K-means 的最近中心分配与高斯混合模型（GMM）的概率分配，知道迭代时哪些量会更新。 |
| Q6 | 最后一题提到大语言模型（LLM）和深度生成模型 | 准备概念辨析。例如，自回归语言模型逐个预测 token，扩散模型从噪声逐步去噪生成样本。复习范围未列出选项，也未点名要比较哪一对模型。 |

## Q7 和 Q8　读代码、算参数、改错误

两题覆盖**卷积／转置卷积**和**注意力**。下面按讲解先后排列，老师没有分别报出两题的题号。

### 卷积与转置卷积

老师举的例子是输入 $28\times28$ 的图像，下采样后再放大，如果转置卷积参数选错，最后会得到 $32\times32$，与目标尺寸不符。此外，老师提醒可能要算**感受野**，即某层一个输出位置能看到原图的多大区域。

**练法。** 沿高、宽各算一次。设输入边长为 $n$、卷积核为 $k$、步幅为 $s$、对称填充为 $p$。在 dilation 为 1 时，普通卷积的输出边长是 $\lfloor(n+2p-k)/s\rfloor+1$，转置卷积是 $(n-1)s-2p+k+\text{output\_padding}$。

- **填参数。** 自拟一条与老师提醒相符的网络，三层均取 $k=3,s=2,p=1$。编码时 $28\to14\to7\to4$。解码要得到 $4\to7\to14\to28$，三层的 output_padding 应依次填 **0、1、1**。若全填 1，就会得到 $4\to8\to16\to32$。
- **算感受野。** 沿一个方向计算，第一层覆盖 3 格。第二层每跨一个输入格相当于跨原图 2 格，感受野变为 $3+2\times2=7$。第三层变为 $7+2\times4=15$。因此第三层一个位置的理论感受野是 $15\times15$。可对照 [Lecture 6a 的 Receptive field size](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-06/Lecture6a.html#Receptive-field-size)。

### Transformer 注意力

老师特别提醒检查 **Query 与 Key 的点积**。读代码时最直接的检查方法是写出每一步的张量形状。以单个注意力头为例，若有 3 个 Query、5 个 Key，每个向量 8 维，则 $Q$ 是 $3\times8$，$K$ 是 $5\times8$。分数矩阵 $QK^\top$ 应为 **$3\times5$**，每一行是同一个 Query 对 5 个 Key 的分数。

**练法。** 按 $QK^\top/\sqrt{d_k}\ \to\ \mathrm{softmax}\ \to\ AV$ 逐行核对。这里 $d_k=8$，$A$ 是沿 Key 方向归一化后的权重，每行和为 1。若 $V$ 是 $5\times d_v$，则输出是 $3\times d_v$。据此能找出漏转置、缩放用错维度、softmax 轴选错等错误。课程中的对应代码见 [Lecture 11a](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-11/lecture11a.html)。

**看课件时留意向量的摆放方式。** 上面的代码每行放一个 token。Lecture 7b 每列放一个 token，所以课件用 $K^\top Q$，每一列给出某个 Query 对所有 Key 的分数。判断转置和 softmax 轴时，先看题目怎样定义输入形状。见 [Lecture 7b 的 Dot-Product Attention](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-07/Lecture7b.html#Dot-Product-Attention)。

## Q9　从生成式分类器推到判别规则

**考法是数学推导。** 老师问的是为什么比较不同类别的分布，就能把生成式模型简化为判别规则。要写出所用的分布假设，指出哪些项在比较类别时相消，再据此得出分类规则。

**练习推法。** 设类别先验是 $\pi_k$。由贝叶斯公式，所有类别的后验都有同一个分母 $p(x)$，所以只需比较 $g_k(x)=\log p(x\mid k)+\log\pi_k$。二分类时，看 $g_1(x)-g_0(x)$ 的正负即可。

例如，若题设给出一维高斯 $x\mid k\sim\mathcal N(\mu_k,\sigma^2)$，两类共享方差，展开平方后，两边的 $x^2$ 项相消，得到

$$
g_1(x)-g_0(x)=\frac{\mu_1-\mu_0}{\sigma^2}x+\frac{\mu_0^2-\mu_1^2}{2\sigma^2}+\log\frac{\pi_1}{\pi_0}.
$$

这就是线性判别分数 $wx+b$，大于 0 时选类别 1。若两类方差不同，$x^2$ 项一般会保留。「共享方差」是这个练习得到线性边界的条件，老师未指定考试使用哪种分布。可对照 [Lecture 2a 贝叶斯分类](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-02/Week2_lecture2a.pdf) 和 [Lecture 3a 判别式分类](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-03/Lecture3a.html)。

## Q10　视觉语言模型与幻觉

**老师点名视觉语言模型（VLM）和幻觉。** 生成图像描述时，模型可能写出看似合理却缺乏视觉证据的内容。可以练习指出具体哪一句超出了图中信息。例如，图里只有自行车，模型写出「一个人正骑车」，其中「有人」和「正在骑」都需要图像证据。

**复习抓手。** 能说明视觉信息怎样参与文本生成，再区别「图像支持的描述」和「模型根据常见搭配补出来的内容」。课堂讲授还强调 CLIP 的图文对比学习。配对图文的表征应更接近，错配图文要能区分，适合用来理解图文对齐。老师把 Lecture 12C 定位为演示练习。可按内容翻 [Lecture 12a 视觉语言模型](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-12/Lecture12a.html) 和 [Lecture 12b 图文对齐](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-12/Lecture12b_CLIP.html)。

## Q11　语言模型后训练策略

**考法是比较策略、解释适用条件，并可能做数值计算。** 老师点名 SFT、GRPO，要求讲各自的优点与局限，特别是 **GRPO 什么时候有效、什么时候失效**。具体要算哪个式子没有公布。

| 方法 | 用什么信号学习 | 优点与局限怎样解释 |
| --- | --- | --- |
| SFT（监督微调） | 给定提示和示范答案，学习生成示范中的 token。 | 有高质量示范时，可以直接教会模型遵循指令与输出格式。效果受示范质量和覆盖面限制。 |
| GRPO（组相对策略优化） | 对同一提示采样多个答案，根据各答案相对本组的奖励调整生成概率。 | 当模型能采出质量不同的答案、奖励能区分好坏时，就有比较信号。若一组答案全对或全错，且都得到相同奖励，该组没有基于相对奖励的改进方向。 |

**计算练习。** 给同一提示的四个回答奖励 $(0,0,1,1)$，均值为 $0.5$，按总体标准差计算也是 $0.5$。忽略数值稳定用的小量，四个相对优势 $(R_i-\bar R)/s_R$ 为 $(-1,-1,1,1)$。先会算，再能解释正负号为什么不同。可对照 [Lecture 11b 的 Post-training](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-11/lecture11b.html)。

## Q12　EM 和 K-means 的迭代怎样对应

**考法是把两套算法逐步对应，并准备数学推导。** 老师在答疑里把范围收窄到「EM 算法与 K-means 的步骤」。复习时要能把“先分配，再更新”写成具体的量。

| 迭代步骤 | 高斯混合模型中的 EM | K-means |
| --- | --- | --- |
| 估计样本属于哪一簇 | E 步计算责任度 $r_{ik}=P(z_i=k\mid x_i)$。同一样本对各簇的责任度之和为 1。 | 把样本分给最近的中心，归属用 0 或 1 表示。 |
| 根据归属更新参数 | M 步按责任度加权更新均值，并可更新混合权重、协方差。 | 每个非空簇的新中心是所分到样本的算术平均。 |

**推导练习。** 固定归属，最小化某簇的加权平方距离 $\sum_i r_{ik}\lVert x_i-\mu_k\rVert^2$。对 $\mu_k$ 求导并令其为 0，可得 $\mu_k=\sum_i r_{ik}x_i/\sum_i r_{ik}$。令 $r_{ik}$ 取硬分配的 0 或 1，就得到 K-means 的中心更新式。若问“为什么是最近中心”，在各簇先验相同、共享球形协方差时，取后验概率最大的簇就等价于取欧氏距离最近的中心。可对照 [Lecture 9a 的 K-means 与 EM](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-09/Lecture9a.html)。

## Q13　扩散模型与训练稳定性

**一题两个小问。** 老师在谈数学推导时点名了 Q13，并举了扩散模型的例子。第一问重点准备扩散机制与训练的推导，另一问准备解释深层网络的训练稳定性。老师复述时确认了这两个方向。

1. **扩散模型。** 会从“前向逐步加噪”写到“反向学习去噪”，并说明训练时的监督信号从哪里来。典型练习是令 $\alpha_t=1-\beta_t$，写出 $x_t=\sqrt{\alpha_t}x_{t-1}+\sqrt{1-\alpha_t}\epsilon_t$。每一步加入独立标准高斯噪声，因此给定 $x_0$，第 $t$ 步可等价采样为 $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$，其中 $\bar\alpha_t=\prod_{j=1}^t\alpha_j$。记录这次加入的噪声 $\epsilon$，就能用平方误差训练网络 $\epsilon_\theta(x_t,t)$ 预测它。老师没有指定推导要在哪一步结束。可对照 [Lecture 10b 的扩散过程与训练目标](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-10/Lecture10b.html#Forward-diffusion-process)。
2. **训练稳定性。** 优先用 Batch Normalization 准备一个能讲清楚的例子。训练时，对每个特征按 mini-batch 求均值和方差，先标准化，再用可学习的 $\gamma,\beta$ 缩放和平移。写成 $y=\gamma(x-\mu_B)/\sqrt{\sigma_B^2+\epsilon}+\beta$。解释时指出，归一化能控制激活值尺度，分母里的 $\epsilon$ 使小方差时的除法更稳定。可对照 [Lecture 7a 的 Batch Normalization](https://yqia03.github.io/Machine-Learning-CS5489-CityUHK/files/lecture-07/Lecture7a.html#Solution:-Batch-Normalization)。

## 复习材料与考场规则

老师说课程讲义覆盖考试所需内容，无需专门重做作业和 tutorial。今年加入了代码题，旧卷可以看重合的知识点。可带**一张纸、双面、手写**。纸张尺寸以课程通知为准。进场后书包放教室两侧。
