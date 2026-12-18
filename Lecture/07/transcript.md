**Speaker 1:**
> Okay, and also, even for the same instance,
好的，而且即使是在同一次例子里，

**Speaker 1:**
>  at different trials, or like at different runs,
 在不同的试验中，或者说在不同的跑次里，

**Speaker 1:**
>  this neuron could be capitalized.
 这个神经元可以加大写。

**Speaker 1:**
>  So this is pretty non-distinctive.
 所以这个基本上不太具有区分性。

**Speaker 1:**
>  Okay.
 好的。

**Speaker 1:**
>  But
 但对于真实循环，你可以看看这个：

**Speaker 1:**
>  for the real loop, you can take a look at this:
 函数，或者我们怎么写它。

**Speaker 1:**
>  functions, or how we write it.
 对。

**Speaker 1:**
>  Yeah.
 所以对于真实循环，就只取决于那个。

**Speaker 1:**
>  So for real loop, it just depends on that.
 所以当数值低于某个特定的——

**Speaker 1:**
>  So when the value is below a specific—
 我是说，低于 0 的话，它就会直接被清掉。

**Speaker 1:**
>  I mean, it's below 0, then it will just wash out.
 它就直接移除。

**Speaker 1:**
>  It just removes.
 因为我们认为负值不会得出任何好的结论

**Speaker 1:**
>  Because we think that
 对生物学家来说。

**Speaker 1:**
>  a negative value will not make any kind of good conclusions
 或者我会说，它应该是那种不会得出结论的。

**Speaker 1:**
>  for the biologists.
 没有好的结论。

**Speaker 1:**
>  Or I would say it should be, like, make no conclusions.
 不，就是没有结论。

**Speaker 1:**
>  No good conclusions.
 对，所以我们可以直接忽略它。

**Speaker 1:**
>  No, just no conclusions.
 所以这就是试验在做的事。

**Speaker 1:**
>  Yeah, so we can just ignore it.
 所以我想把真实循环和机器人联系在一起的原因是

**Speaker 1:**
>  So this is what the trial is doing.
 因为真实循环和机器人都在引入某种稀缺性。

**Speaker 1:**
>  So the reason why I want to associate the real loop with the robot
 在网络里。

**Speaker 1:**
>  is because both real loop and robot is introducing some sparsity.
 连接。

**Speaker 1:**
>  In the network.
 比如说，当——当数值低于 0 的时候，

**Speaker 1:**
>  Connection.
 它就会被读取出来，好吗，

**Speaker 1:**
>  Say, like, when the— when the value is below 0,
 然后输出就不会被传递。

**Speaker 1:**
>  then it will be read out, okay,
 给其他的。

**Speaker 1:**
>  and then the output will not be transmitted.
 然后当我们把训练输回到患者身上时，

**Speaker 1:**
>  To the rest.
 好，我们不只是传输表单，

**Speaker 1:**
>  And then when we are transferring the training back to the patient,
 我们只是传输背景信息，好吗，

**Speaker 1:**
>  okay, we are not just transferring the form,

**Speaker 1:**
>  we are just transferring the background, okay,
 一方面，比如说，假设这个神经元——

**Speaker 1:**
>  on one hand,
 好，首先，这个神经元肯定不会接收任何梯度。

**Speaker 1:**
>  like, suppose this neuron—
 好，我是说，我是说，就这一点而言。

**Speaker 1:**
>  Okay, so first of all, this neuron will definitely receive no gradient.
 它不会接收任何梯度。

**Speaker 1:**
>  Okay, I mean, I mean, just for this.
 同时，既然它不接收梯度，

**Speaker 1:**
>  It will receive no gradients.
 那么这个梯度就不会从这个神经元传递回去

**Speaker 1:**
>  And at the same time, because it receives no gradients,
 到这个神经元。

**Speaker 1:**
>  then no gradients will be transmitted back from this neuron
 我不确定你能不能清楚看到我的鼠标。

**Speaker 1:**
>  to this neuron.
 所以我想说的是，比如说，这个中间的神经元。

**Speaker 1:**
>  I'm not sure if you can see my mouse clearly.
 好，所以当这个是 0 的时候——

**Speaker 1:**
>  So what I'm saying is about, like, this middle neuron.
 首先，它不会接收任何梯度。

**Speaker 1:**
>  Okay, so when this is 0—
 好，而且也没有什么梯度回到它那里

**Speaker 1:**
>  so first of all, it will receive no gradients.
 从这个回到那个。

**Speaker 1:**
>  Okay, and also, there's no gradients back to it
 然后它会——实际上它会把那个用于更新

**Speaker 1:**
>  from this one to this one.
 不同图层里的神经元。

**Speaker 1:**
>  And then it makes— it actually makes that for the update
 它只会接收与——相关的梯度

**Speaker 1:**
>  of the neuron in the different layer.
 基本上是与这个——相关的——

**Speaker 1:**
>  It will only receive gradients back related to—
 我是说，第二个可观测对象。

**Speaker 1:**
>  and basically back related to, like, this the—

**Speaker 1:**
>  I mean, the second observable.
 在——在数据图层里。

**Speaker 1:**
>  In the— in the data
 好，所以我们实际上是在建立连接

**Speaker 1:**
>  layers.
 让不同的神经元之间之间的连接是稀缺的。

**Speaker 1:**
>  Okay, so we are actually making the connection

**Speaker 1:**
>  to the different neurons with sparsity.

**Speaker 1:**
>  And
 而且实际上，当我们在考虑梯度交换时，

**Speaker 1:**
>  actually, so when we are considering about the gradients permutation,
通过更为稀疏的连接，

**Speaker 1:**
> With much more sparse connection,
 我们会让模型更加聚焦。

**Speaker 1:**
>  we're having the model to be more focused.
 也许，也许——好吧，

**Speaker 1:**
>  Maybe, maybe—okay,
 所以这个神经元有——

**Speaker 1:**
>  so this neural is has—
 我的意思是，它具有很高的相关性，

**Speaker 1:**
>  I mean, it's having some high correlation
 与这个神经元指数 2，

**Speaker 1:**
>  with this neural index 2,
 以及这个 2。

**Speaker 1:**
>  and also this 2.
 而且它与这个 2 没有相关性。

**Speaker 1:**
>  And it has no correlation with this 2.
 所以如果你在传输——

**Speaker 1:**
>  So if you're transferring—
 也许我们就用 MNIST 的识别，

**Speaker 1:**
>  maybe we can just take the MNIST recognition,
 这是一个例子。

**Speaker 1:**
>  that's one example.
 比如说，当你试图识别

**Speaker 1:**
>  So like, when you are trying to recognize
 一张图像是否为 0，

**Speaker 1:**
>  whether an image is 0 or not,
 好，那么只要传输类别 0，

**Speaker 1:**
>  okay, so just transferring the class 0,
 当你在传输模式时，

**Speaker 1:**
>  when you are transferring the pattern,
 你把它识别为例子为 0，

**Speaker 1:**
>  you recognize it as an example to be 0,
 你会不会太在意是否有任何水平条，

**Speaker 1:**
>  will your carry too much about if there's any horizontal bar
 在末尾？

**Speaker 1:**
>  at the end?
 不会，对吧？

**Speaker 1:**
>  No, right?
 而且你也不会考虑是否有任何水平条，

**Speaker 1:**
>  And you will not consider if there's any horizontal bar
 在顶部。

**Speaker 1:**
>  at the top.
 因为——因为那是两个特征，

**Speaker 1:**
>  Because— because those are two features
 在 2 和 5 里都非常重要。

**Speaker 1:**
>  that are very important to recognize in 2 and 5.
 好吗？

**Speaker 1:**
>  Okay?
 你只会关注是否有一个空的圆形区域，

**Speaker 1:**
>  You will only focus on if there is an empty circle area,
 并且包含一张图像。

**Speaker 1:**
>  with an image.
 而这会是一个非常重要的特征。

**Speaker 1:**
>  And this will be very important feature.
 而这个特征可以由某个特定的神经元来指令。

**Speaker 1:**
>  And this feature
 好吗？

**Speaker 1:**
>  could be like instructed by a specific neural.
 我们想确保更加聚焦，

**Speaker 1:**
>  Okay?
 也许这里连接的那些神经元

**Speaker 1:**
>  And we want to ensure to be more focused

**Speaker 1:**
>  maybe the neural that are connected here

**Speaker 1:**
>  okay they are very robust
 它们对识别内部的空白区域非常有韧性，

**Speaker 1:**
>  to identify
 在图像之内，

**Speaker 1:**
>  the internal empty area
 而对于所有的——我是说，比如这类神经元，

**Speaker 1:**
>  within an image

**Speaker 1:**
>  and for all of the— I mean, like for this kind of neural neurons
 在用于识别神经元时它们可能没有任何价值，

**Speaker 1:**
>  they may show no value when it is used for recognizing neural
 但它们在识别是否有条的时候可能相当强，

**Speaker 1:**
>  but they may be pretty strong in recognizing if there is a bar
 我是说水平条，

**Speaker 1:**
>  I mean a horizontal bar
 在图像的末端或顶部。

**Speaker 1:**
>  at the end or at the top of the image.
 好，所以我们不需要把它们打磨平。

**Speaker 1:**
>  Okay, so we do not have to smooth them.
 整体上。

**Speaker 1:**
>  Altogether.
 但更深层的神经元可能有不同的专长，

**Speaker 1:**
>  But just a deeper neural may have different expertise,
 不同的知识。

**Speaker 1:**
>  different knowledge.
 好吗？

**Speaker 1:**
>  Okay?
 另一个例子是，我是说，

**Speaker 1:**
>  And another
 这其实是我们之后会谈到的内容，

**Speaker 1:**
>  example is that so I mean
 也就是继续——谈图像识别，

**Speaker 1:**
>  it is actually something that we will talk about later,
 我们有互联网数据集。

**Speaker 1:**
>  which is just moving— talking about the image recognition
 我是说，这现在是另一个很重要的点，好吗，

**Speaker 1:**
>  we are having the internet dataset.

**Speaker 1:**
>  I mean, so this is a very else now, okay,
 我想它实际上是在 2011 年发表的。

**Speaker 1:**
>  it's actually published in the year 2011, I guess.
 所以这个数据集实际上构成了基础，

**Speaker 1:**
>  So this dataset is actually forming the foundation
 支撑了许多技术，并且它包含——

**Speaker 1:**
>  of many
我们还会有一些乐队；

**Speaker 1:**
>  contributing techniques and it involves—
 我们会有一些特定的歌剧，对吧，

**Speaker 1:**
> And we'll have some bands;
 比如这栋楼，或者汽车、自行车，

**Speaker 1:**
>  we'll have some specific operas, right,
 或者飞机。

**Speaker 1:**
>  like this building, or the car, bicycle,
 所以，就是说，假设。

**Speaker 1:**
>  or the airplane.
 然后，呃，其实，为了识别不同类型的巴士，

**Speaker 1:**
>  So, like, given.
 比如识别动物，或者比如植物，

**Speaker 1:**
>  And, uh, and actually, to recognize different types of buses,
 或者识别那些不同的物体。

**Speaker 1:**
>  like recognize animals, or like plants,
 我们其实是在聚焦不同的代表性特征，对吧？

**Speaker 1:**
>  or recognizing those different objects.
 比如说，当我们在识别动物时，

**Speaker 1:**
>  We're actually focusing on different representative features, right?
 一个主要特征是它们的共同事件，

**Speaker 1:**
>  Say, like, when we're recognizing the animals,
 也就是缓存里的对象。

**Speaker 1:**
>  one primary feature is that common events,
 好，当我们在识别一些植物时，

**Speaker 1:**
>  the object in the cache.
 我们会说它的......是什么。

**Speaker 1:**
>  Okay, when we're recognizing some plants,
 那里的印刷颜色，对吧？

**Speaker 1:**
>  we're saying what is the.
 呃，然后也许对于其他一些，比如识别植物的情况，

**Speaker 1:**
>  Print color there, right?
 我们会说，呃，它们是不是有两只翅膀，

**Speaker 1:**
>  Uh, and maybe for some other, like, recognizing plants,
 或者它是在......呃，我是说，

**Speaker 1:**
>  we're saying there are, uh, whether there are two wings,
 它是在空气中的，对吧？

**Speaker 1:**
>  or whether it is in the, uh, I mean,
 所以，所以，为了识别不同的类别，

**Speaker 1:**
>  whether it is in the air, right?
 我们其实需要有不同的聚焦点。

**Speaker 1:**
>  So, so, to recognize different categories,

**Speaker 1:**
>  we actually need to have different focus.
 但我们不可能把所有的敏感性都聚焦在

**Speaker 1:**
>  But we cannot
 把所有窗户都对准室内。

**Speaker 1:**
>  have all of the sensitivities focused

**Speaker 1:**
>  to be indoors in all of the windows.
 不过我们会尝试把不同的神经元结合起来，

**Speaker 1:**
>  But we will try to
 在同一个神经网络里，用不同的专长。

**Speaker 1:**
>  combine different neurons
 而且每个神经元只会在

**Speaker 1:**
>  with different expertise in the same neural network.
 当它处在......我是说，每个神经元只会在

**Speaker 1:**
>  And each neuron will only work
 它处在......的时候才会活跃，好吗？

**Speaker 1:**
>  when it is in the, I mean, each neuron will only be active
 但是，但是再说一次，这个神经元是否擅长识别

**Speaker 1:**
>  in it when it is in, okay?
 某一种方法，这对我们任何人都不是不同的。

**Speaker 1:**
>  But, but again, whether this neuron is good at recognizing
 这其实是从根本上学会的。

**Speaker 1:**
>  a certain method, this is not different by any of us.
 但仅仅是通过这种远程操作，

**Speaker 1:**
>  This is actually fundamentally learned.
 我们就能促成这种专门化，

**Speaker 1:**
>  But just with this kind of remote operation,
 让不同的神经元得到特异化。

**Speaker 1:**
>  we are enabling such kind of specialization

**Speaker 1:**
>  of different neurons.
 好，所以这就是比如远程应用的好处。

**Speaker 1:**
>  Okay, so
 而且，这也是稀缺性的好处。

**Speaker 1:**
>  this is the benefits of the, like, applying remote.
 好，所以这是一个例子。

**Speaker 1:**
>  And also, this is also the benefits of sparsity.
 嗯，还有一件我想提到的事，

**Speaker 1:**
>  Okay, so this is one example.
 就是关于网络优先级，

**Speaker 1:**
>  Um, and another thing that I want to mention,
 我是说，这和背景故事非常相似。

**Speaker 1:**
>  which is about the network prioritization,
 我是说，非常相似，我是说，非常接近电网管理的问题，

**Speaker 1:**
>  I mean, this is a very similar to the backstore.
 这是由网络深度造成的。

**Speaker 1:**
>  I mean, very similar, I mean, very close to the grid management issue,
 所以这意味着什么。

**Speaker 1:**
>  caused by the depth of the network.
 所以在早期阶段，我们提到过，网络

**Speaker 1:**
>  So what it means.

**Speaker 1:**
>  So at early stage, we have mentioned that with the network
 仍然很深，梯度会相当小，对吧，

**Speaker 1:**
>  is still deep, the gradients will be pretty small, right,
 当它传输到细胞时。

**Speaker 1:**
>  when it's transmitting to the cell.
 然后我们很容易做一件事：

**Speaker 1:**
>  And then we can easily do one thing:
 直接应用缩放。

**Speaker 1:**
>  just apply the scaling.
 对吧？

**Speaker 1:**
>  Right?
 所以即使它太小，

**Speaker 1:**
>  So even if it's too small,
 那就把梯度乘以一个非常强的，

**Speaker 1:**
>  then just multiply the gradient with a very strong,
 我是说，非常大的缩放器，

**Speaker 1:**
>  I mean, very large scaler,
 让它，我是说，让它变得很快，

**Speaker 1:**
>  to make it, I mean, make it fast
 达到一个合理的比例。

**Speaker 1:**
>  to a reasonable scale.
 以便便于建模。

**Speaker 1:**
>  To facilitate modeling.
 对吧？

**Speaker 1:**
>  Right?
是的。

**Speaker 1:**
> Yes.
 你怎么定义，或者说，具体说明

**Speaker 2:**
>  How can you define or, like, specify
 相应的态度是什么？

**Speaker 2:**
>  the corresponding attitude?
 如果有什么小技巧——

**Speaker 1:**
>  If there's any trick—
 另外，当扫描仪太大时，

**Speaker 2:**
>  And also, when the scanner is too large,
 它实际上会引发另一个问题。

**Speaker 2:**
>  it will actually cause another problem.
 这叫做——

**Speaker 1:**
>  Which is called—
 这叫做曝光。

**Speaker 2:**
>  Which
 对。

**Speaker 2:**
>  is exposure.
 因为，我是说，在第一节课里

**Speaker 1:**
>  Right.
 我提到过

**Speaker 2:**
>  Because, I mean, at the first lecture
 我们之所以想要有

**Speaker 2:**
>  of this course, I had mentioned
 某种理论，是因为我们并不是在表示

**Speaker 2:**
>  that the reason why we want to have
 每个数字都完美无缺，

**Speaker 2:**
>  some theory is because we're not representing
 每个数只是用一个固定的数来表示，

**Speaker 2:**
>  each number perfectly,
 或者说是比特。

**Speaker 2:**
>  each number is only represented by a fixed number only,
 对，所以比如用 8 个比特，

**Speaker 2:**
>  or bits.
 我们只能在其中的整数表示。

**Speaker 1:**
>  Right, so like with 8 bits,
 从 0 到 200。

**Speaker 1:**
>  we can only represent integers within.
 对。

**Speaker 1:**
>  From 0 to 200.
 所以，所以在扫描仪这种情况下，

**Speaker 2:**
>  Right.
 我是说，非常大的扫描仪，

**Speaker 1:**
>  So, so with kind of scanner,
 就会很容易——

**Speaker 1:**
>  I mean, very large scanner,
 我是说，因为缺陷——

**Speaker 1:**
>  it will be very easy—
 我是说，对数字的不完美表示

**Speaker 1:**
>  I mean, because of the imperfection—
 用某种曝光特征的整数来表示。

**Speaker 1:**
>  I mean, imperfect representation of the numbers
 所以，只是尝试应用某个扫描仪

**Speaker 1:**
>  with integers of some exposure feature.
 是没有意义的。

**Speaker 1:**
>  So, just trying to apply some scanner

**Speaker 1:**
>  will make no sense.
 而且，而且，应用扫描仪里的具体术语

**Speaker 2:**
>  And, and
 也叫做网络。

**Speaker 2:**
> , and the concrete term in applied scanner

**Speaker 2:**
>  is also called network.
 强化学习。

**Speaker 1:**
>  Re
 也就是说，我们只是应用了

**Speaker 1:**
> inforcement learning.
 既应用了数值，也应用了它的互补项

**Speaker 2:**
>  Which is, which means that we have just applied
 这个数值的。

**Speaker 2:**
>  both the value and also the reciprocal

**Speaker 2:**
>  of this value.
 特定的延迟，对吧？

**Speaker 1:**
>  Particular lat
 所以，那样的话就可能变成一团乱。

**Speaker 1:**
> ency, right?
 那——但即便如此，还是很难，比如说，

**Speaker 1:**
>  So, so then it could be, like, chaos.
 确定该取什么数值

**Speaker 2:**
>  That's— but still, it's very hard to, like,
 在每一层。

**Speaker 2:**
>  determine what the value should be
 好。

**Speaker 2:**
>  at each layer.
 所以，我们再提出另一个术语。

**Speaker 1:**
>  Okay.

**Speaker 2:**
>  So, we are offering another term.
 而且因为我们想要避免

**Speaker 2:**
>  And because since we are trying to prevent
 这种相当小的梯度问题，

**Speaker 2:**
>  this kind of pretty small gradient issue,
 那我们为什么不试着限制

**Speaker 2:**
>  then why don't we just try to constrain
 每一个——的数值呢？

**Speaker 2:**
>  the value of each—
 我是说，限制这个数值的范围

**Speaker 2:**
>  I mean, constrain the range of the value
 在每一层。

**Speaker 2:**
>  at each layer.
 所以，这样的话——我们是在尝试

**Speaker 1:**
>  So, is that— in that way, we are trying
 说我们在学习一些扫描仪

**Speaker 1:**
>  to say that we are learning some scanners
 或者某种——或者，我是说，另一种——

**Speaker 1:**
>  or some— or, I mean, another—
 但只是为了学习一些参数。

**Speaker 1:**
>  but just to learn some parameters.
 它需要调整。

**Speaker 2:**
>  That it has adjust.
 数值的范围。

**Speaker 2:**
>  The range of value.
 确保它是围绕 0 居中的，

**Speaker 1:**
>  To make sure it is centered around 0,
 并且能——然后再进行缩放。

**Speaker 1:**
>  and can— and then scales.
 在一个合理的范围内。

**Speaker 2:**
>  In
 也许可以减去 22，

**Speaker 2:**
>  a kind of reasonable range.
 或者比如减去 55。

**Speaker 2:**
>  Maybe it can minus 22,
 好。

**Speaker 2:**
>  or, like, minus 55.

**Speaker 1:**
>  Okay.
 而这个运算正是批量规范的意思。

**Speaker 2:**
>  And this oper
 所以批量规范的意思是，当我们——

**Speaker 2:**
> ation is exactly what the batch normalization means.
 我是说，因为当我们处理一个非常大的数据集时，

**Speaker 2:**
>  So batch normalization means is that when we are—
 我们并不是想把它们全部放进去

**Speaker 2:**
>  I mean, because when we are doing a very large dataset,
 放进网络扫描仪里，对吧？

**Speaker 2:**
>  we are not trying to fit all of them
 而是只是把它们的一批数据表示出来，

**Speaker 2:**
>  into the network scanner, right?
而问题是混合的。

**Speaker 2:**
>  But we are just representing a batch of them,
 好。

**Speaker 1:**
> And the problem is a mix.
 然后我们需要把样本匹配好，

**Speaker 1:**
>  Okay.
 放进网络里。

**Speaker 1:**
>  Then we need to match our samples
 为了做一些计算，

**Speaker 1:**
>  into the network.
 然后我们可以在结果里再重复这个过程，

**Speaker 1:**
>  To do some calculation,
 在最后。

**Speaker 1:**
>  and then we can repeat this process again
 好。

**Speaker 1:**
>  at the end.
 而且在每一批里，

**Speaker 2:**
>  Okay.
 我们可以计算平均值，

**Speaker 1:**
>  And within each batch,
 以及标准偏差，

**Speaker 1:**
>  we can calculate the mean
 也就是批中各样本的偏差。

**Speaker 1:**
>  and also the standard deviation
 然后我们把它丢进去，

**Speaker 1:**
>  among samples within the batch.
 并且再除以变换标准，

**Speaker 1:**
>  And then we dump it,
 也就是偏差。

**Speaker 1:**
>  and also divide it by the transforming standard

**Speaker 1:**
>  deviation.
 以确保输出值

**Speaker 2:**
>  To ens
 能够处在正常域内。

**Speaker 2:**
> ure the output value
 所以正常分布的意思是，

**Speaker 2:**
>  will be located within a normal domain.
 一个以 0 为中心的部分分布，

**Speaker 2:**
>  So normal distribution means
 你知道的，标准偏差大概是 1。

**Speaker 2:**
>  that a portion distribution centered at zero
 好。

**Speaker 2:**
>  and, you know, like with standard deviation at 1.
 但当然，我们并不是在说

**Speaker 2:**
>  Okay.
 完美的规范化并不总是有益于

**Speaker 1:**
>  But of course, we are not saying
 网络训练。

**Speaker 1:**
>  that a perfect normalization is always good
 所以，比如说，把网络限制住，

**Speaker 1:**
>  for the network training.
 或者说，限制这个值，

**Speaker 1:**
>  So, like, constraining the network
 也就是每一层的输出值。

**Speaker 1:**
>  or, I mean, constraining the value
 要达到完美的。

**Speaker 1:**
>  of output of each layer.

**Speaker 2:**
>  To be within a perfect.
 规范化的话，正常分布是好的。

**Speaker 1:**
>  Normalization,
 而且其实这非常难。

**Speaker 1:**
>  a normal distribution is good.
 对吧。

**Speaker 1:**
>  And actually, this is very hard.
 所以我们可以调整对应的平均值，

**Speaker 1:**
>  Right.
 我是说，我是说，那个标量，

**Speaker 2:**
>  So we can adjust the corresponding mean
 以及参数的偏移，

**Speaker 2:**
>  I mean, I mean, the scalar
 也就是伽马和贝塔。

**Speaker 2:**
>  and also the shift in parameters,
 好，所以，所以你可以看到，

**Speaker 2:**
>  which is the gamma and the beta.
 贝塔算是在调整，呃，

**Speaker 1:**
>  Okay, so, so you can see
 我是说，中心。

**Speaker 1:**
>  the beta is kind of adjusting the, uh,
 而伽马算是在调整

**Speaker 1:**
>  I mean, the center.
 比例尺。好。

**Speaker 2:**
>  And gamma is kind of adjusting
 所以其实，这非常类似于

**Speaker 2:**
>  the scale. Okay.
 某种，我是说，像我们之前看过的高斯混合模型，

**Speaker 1:**
>  So actually, this is very similar
 就是我们之前引入的那个，

**Speaker 1:**
>  to some I mean, like the Gaussian mixture model
 当时我们在讲逻辑回归。

**Speaker 1:**
>  that we introduced before,
 或者说，你是某种贝叶斯式的，

**Speaker 1:**
>  when we were talking about the logistic regression.
 用来做分类的分类器。

**Speaker 1:**
>  Or, like, you being some Bayesian
 对。

**Speaker 1:**
>  classifier to do the classification.
 所以我们首先，嗯，首先我会用

**Speaker 2:**
>  Right.
 一些，我是说，定义一个模型，

**Speaker 1:**
>  So we are first well, first I use
 一些模型特征，比如高斯模型，

**Speaker 1:**
>  some I mean, defining some model,
 然后我们用这些样本

**Speaker 1:**
>  some model characteristics, like a Gaussian model,
 来学习高斯模型里的参数。

**Speaker 1:**
>  and then we are using the samples
 对。

**Speaker 1:**
>  to learn the parameters within the Gaussian model.
 而在这里也是一样，基本上在每一层，

**Speaker 1:**
>  Right.
 我们会用我们已有的样本，

**Speaker 1:**
>  And here, similarly, basically at each layer,
 来估计最佳平均值，

**Speaker 1:**
>  we are using the samples that we have
 以及标量数值，

**Speaker 1:**
>  to estimate the best mean
 这些都应该适用。

**Speaker 1:**
>  and also the scalar values,
 这样一来，我们就能确保

**Speaker 1:**
>  which should apply.
 模型输出会处在，比如说，

**Speaker 1:**
>  And in this way, we can ensure
 在一个相对不错的范围内。

**Speaker 1:**
>  the model outputs will be, like, located
 而且，伽马和贝塔

**Speaker 1:**
>  within a relatively good range.
 也会是固定的。

**Speaker 2:**
>  And also, the gamma and beta
 我是说，它们是通过适应性来学习的，

**Speaker 2:**
>  will also be, like, fixed.
 在模型训练过程中，

**Speaker 2:**
>  I mean, they are adaptively learned
 并且在模型训练之后会变得固定。

**Speaker 2:**
>  during the model training,
 换句话说，好，

**Speaker 2:**
>  and will be fixed after the model training.
 其实我需要提到

**Speaker 1:**
>  So in other words, okay,
 一件事。

**Speaker 1:**
>  so actually I so I need to mention
 首先，这里的平均值以及西格玛，

**Speaker 1:**
>  one thing.
 我们实际上在使用一种技术，

**Speaker 1:**
>  So first, the mean and also the sigma here,
我们没有在掉。

**Speaker 1:**
>  we are actually using a technique
 你没有把它掉下去，但你把它调整了。

**Speaker 1:**
> We were not dropping.
 但律师——这是因为每一次

**Speaker 1:**
>  You didn't drop it, but adjusted it.
 我们都在喂一批数据，

**Speaker 1:**
>  But the lawyer— This is because at each time
 但不是每一次，对吧？

**Speaker 1:**
>  we are always feeding a batch of data,
 所以基本上这意味着，给第一批数据时，

**Speaker 1:**
>  but not every time, right?
 我们用这批数据，也许那100个例子

**Speaker 1:**
>  So basically it means that giving the first batch,
 来估计——我是说，初始μ

**Speaker 1:**
>  we are using this batch, maybe those 100 examples
 以及σ，好吗？

**Speaker 1:**
>  to estimate the— I mean, the initial mu
 然后到第二批数据时，

**Speaker 1:**
>  and the sigma, okay?
 我们肯定会先计算平均值

**Speaker 1:**
>  And then at the second batch,
 以及第二批数据的标准差，

**Speaker 1:**
>  we'll definitely first calculate the mean
 然后得到两个不同的μ和σ。

**Speaker 1:**
>  and also the standard deviation of the second batch,

**Speaker 1:**
>  and then produce those two different mu and sigma.
 好，但这里有很多复杂的细节

**Speaker 1:**
>  Okay, but there are many complicated details
 比如该怎么计算这个抽象平均值，

**Speaker 1:**
>  for, like, how to calculate this drawing average,
 但我们就不深入太多细节了，好吗？

**Speaker 1:**
>  but we'll not get into too much detail about that, okay?
 不过就目前m和σ而言，

**Speaker 1:**
>  But just so far about the mu and sigma,
 它不是单独计算一次，

**Speaker 1:**
>  it's not calculated once,
 而是会自动或持续更新

**Speaker 1:**
>  but it's automatically or continually updated
 在训练过程中，或者在所有批次里

**Speaker 1:**
>  along the training or in all of the batches
 也就是我们按顺序喂给模型的那些批次。

**Speaker 1:**
>  that we are feeding to the model in sequence.
 但β的问题是，它们有点像，

**Speaker 1:**
>  But the problem with beta, they are like, kind of,
 可以学习的先验条件。

**Speaker 1:**
>  learnable priors.
 它们会不断更新，好吗？

**Speaker 1:**
>  They are keep updated, okay?
 所以这个γ和β可以——

**Speaker 1:**
>  So this gamma and beta can be—
 我是说，实际上它起到一种分布量的作用，

**Speaker 1:**
>  I mean, actually serves as a type of scalar,
 我们把它应用到回归预测上。

**Speaker 1:**
>  that we have applied to the regression prediction.
 所以我们并不是要去重定义任何分布量，

**Speaker 1:**
>  So we are not trying to redefine any scalar,
 而只是学习一些分布量

**Speaker 1:**
>  but we are just learning some scalars
 这些对模型预测的稳定性有帮助。

**Speaker 1:**
>  that is good for the stability of the model prediction.
 这里有一整条很大的神经网络链。

**Speaker 1:**
>  There are a whole big neural network chain.
 好吗？

**Speaker 1:**
>  Okay?
 所以基本上在测试时——

**Speaker 1:**
>  And so basically at the test time—
 好，m、σ、γ和β这两个，

**Speaker 1:**
>  Okay, both the mu sigma gamma and beta,
 它们都是固定的。

**Speaker 1:**
>  they're all fixed.
 所以从这个角度看，我们仍然在使用一些分布量

**Speaker 1:**
>  So in that way, we are still using some priors
 在学习的梯度分离之后

**Speaker 1:**
>  after the learnable gradient separation
 或者通过运行平均值。

**Speaker 1:**
>  or through the running average.
 我们把这些分布量当作固定值来用

**Speaker 1:**
>  We are using those priors as fixed value
 来便于——我是说，让测试的表现更好。

**Speaker 1:**
>  to facilitate— I mean, the performing test.
 好吗？

**Speaker 1:**
>  Okay?

**Speaker 1:**
>  Um, and of course, so there are some specific techniques.
 嗯，当然，还有一些特定的技术。

**Speaker 1:**
>  I mean, kind of metrics, like how to apply the batch logic.
 我是说，一些指标，比如如何应用批量逻辑。

**Speaker 1:**
>  So first of all, like, the— I mean, the batch logic
 所以首先，比如说——我是说，批量逻辑

**Speaker 1:**
>  will primarily— primarily, okay, even though it.
 主要会——主要会，好吧，尽管它......

**Speaker 1:**
>  Should, but I would say primarily batch logic
 应该是这样，但我会说主要的批量逻辑

**Speaker 1:**
>  is for after the linear equation.
 是在线性方程之后。

**Speaker 1:**
>  Okay?
 好吗？

**Speaker 1:**
>  And this is actually because when we are talking
 而这其实是因为当我们在讨论

**Speaker 1:**
>  about the transformer structure, the— I mean, like,
 变换器结构时，那个——我是说，比如说，

**Speaker 1:**
>  weird to put the normalization layers—
 把规范化层放进去很奇怪——

**Speaker 1:**
> I mean, public
我的意思是，公众人物会去投资，呃，最终把最好的放在哪里。

**Speaker 1:**
>  figure to, like, invest in, um, where to put the best of later.
 我们会让模型看起来很聪明。

**Speaker 1:**
>  We'll make the model look smart.
 这听起来有点蠢，但实际上会导致一个非常有名的神经"sticker"，带着成千上万名科学家参与。

**Speaker 1:**
>  Which sounds about stupid, actually, but

**Speaker 1:**
>  it's actually resulting in a very famous neurosticker with tens of thousands of scientists.

**Speaker 1:**
>  Yeah, but anyway,

**Speaker 1:**
>  like, particularly for the conclus
 对，不过总之，尤其是关于结论型神经网络，我们并不是要在结论之后再去应用最好的，好吗，

**Speaker 1:**
> ional neural networks, we're

**Speaker 1:**
>  not trying to apply the best of after the conclusion, okay,

**Speaker 1:**
>  because the best
 因为最好的会尝试把这个特征的每个维度单独考虑，

**Speaker 1:**
>  of will try to

**Speaker 1:**
>  consider each dimension of the feature separately,

**Speaker 1:**
>  but I mean, it will
 但我的意思是，这实际上会和结论性计算的内部宏会产生一些冲突。

**Speaker 1:**
>  actually cause some conflict with
 所以我们通常会把最好的用在线性层面上，对，

**Speaker 1:**
>  the internal macro for the conclusional calculation.

**Speaker 1:**
>  So we'll typically apply best of for the linear layers, yeah,

**Speaker 1:**
>  and also for the best

**Speaker 1:**
>  of here we can mention that
 另外在最好的这里我们也可以提到，我的意思是，典型做法是：线性层面的偏差并不是关于那个的。

**Speaker 1:**
> , I mean, the typical practice
 好，也就是这个β。

**Speaker 1:**
>  is that the bias of the linear layer is not about that.
 所以，所以β并不意味着差别太大，呃，好，

**Speaker 1:**
>  Okay, which means this beta.

**Speaker 1:**
>  So, so beta doesn't mean too much, uh, difference, okay,

**Speaker 1:**
>  so I mean, because for, for the
 我的意思是，因为对g和β来说，当它们第一次设定时，会用，呃，合理的数值来初始化。

**Speaker 1:**
>  gut and beta, when they're first
 所以基本上g应该是1，β应该是0，好，

**Speaker 1:**
>  set, they're initialized with, uh, reasonable values.

**Speaker 1:**
>  So basically gut should be 1, and beta should be 0, okay,

**Speaker 1:**
>  and actually updating
 而且实际上，把这种0初始值更新一段很长时间——嗯，也不会带来太大差别。

**Speaker 1:**
>  this kind of 0
 之后我们再训练。

**Speaker 1:**
>  initial value over a long-term—well, not make too much difference.
 所以偏差并不会带来显著差别，

**Speaker 1:**
>  After that we train.

**Speaker 1:**
>  So bias does not make significant difference,
 但很可能尺度会被，呃，彻底更新。

**Speaker 1:**
>  but probably the scale just got will be, like, completely updated.
 我的意思是，会被显著更新，我觉得。

**Speaker 1:**
>  I mean, like, significantly updated, I think.

**Speaker 1:**
>  Like, the—I mean, the gut value should b
 比如说，g的数值应该是——我的意思是，可能会变成2或3，或者，呃，升到4，对。

**Speaker 1:**
> e, I mean, could be, like, may

**Speaker 1:**
> be like 2 or 3 or, like, went to 4, yeah.

**Speaker 1:**
>  U

**Speaker 1:**
> m, so here there
 嗯，所以这里有一些例子，比如该不该对某些情况应用最好的。

**Speaker 1:**
>  are some, like, examples of
 比如说，性能大概是什么样，好，

**Speaker 1:**
>  whether to apply the best of for some.
 所以我觉得在这个，呃，第一个例子里，嗯，

**Speaker 1:**
>  To say, what's the performance of look like, okay,
 哦对，其实你可以直接查出来。

**Speaker 1:**
>  so I think in this, uh, first example, um,
 你可以自定义网络架构。

**Speaker 1:**
>  oh yes, actually you can just find it out.
 就这样。

**Speaker 1:**
>  You can customize the network architecture.
 哦对对，所以你可以直接——对，

**Speaker 1:**
>  There.

**Speaker 1:**
>  Oh yeah, yeah, so you can just—yeah,

**Speaker 1:**
>  you can apply
 你可以应用某种......

**Speaker 1:**
>  some kind of
 所以在线性层面里，

**Speaker 1:**
> .
 应该会有一些——对，

**Speaker 1:**
>  So within the linear layer,
 所以首先，我们会说，比如说，

**Speaker 1:**
>  there should be some—yeah,
 到底要不要应用那个，对吧？

**Speaker 1:**
>  so first of all, we'll say, like,
 另外你也可以自己试一下，

**Speaker 1:**
>  whether to apply that or not, right?
 比如说，你能不能把各个层的最好的结果用上，

**Speaker 1:**
>  And also you can try by yourself,
 在线性层之后。

**Speaker 1:**
>  say, like, whether you can best of layers or not,
 但我可能会说，最好是在真正的那个之后再应用，

**Speaker 1:**
>  after the linear layers.
 应该是——所以我们不会往上走，

**Speaker 1:**
>  But probably I would say just apply it after the actually one,
回到5。

**Speaker 1:**
>  should be—so we're not going up,
 对。

**Speaker 1:**
> Back to 5.
 所以就，呃，就只是绝对值。

**Speaker 2:**
>  Yeah.
 对。

**Speaker 1:**
>  So just, uh, just absolute ones.
 哦，其实，这——这个，嗯，

**Speaker 2:**
>  Yeah.
 我是说，你不应该在后面加背景。

**Speaker 1:**
>  Oh, actually, it's— it's, um,
 所以放在2之后，因为那个——的输出——

**Speaker 1:**
>  I mean, you should not put the backdrop after.
 在2之后应该是最长的，对吧？

**Speaker 1:**
>  So after 2, because the output of the—
 所以——而且在加载时，我们需要应用最大值

**Speaker 1:**
>  after 2 should be the longest, right?
 大概在两种配置之间的10到20，对吧？

**Speaker 1:**
>  So— And for loadage, we need to apply the top max
 但如果你还是应用背景，

**Speaker 1:**
>  to, like, 10 to 20 from both configurations, right?
 那你其实又在对加载做了另一次规范化，

**Speaker 1:**
>  But if you still apply the backdrop,
 这肯定不是交互式的，好吗？

**Speaker 1:**
>  then you're actually doing another normalization about the loadage,
 所以——所以背景，呃，只应用在

**Speaker 1:**
>  which is definitely not interactive, okay?
 特征上，而不是在加载上，好吗？

**Speaker 1:**
>  So— so the backdrop, uh, is only applied
 对。

**Speaker 1:**
>  on the features but not on the loadage, okay?

**Speaker 1:**
>  Yeah.
 当然还有另一套训练需要考虑，

>  嗯。
 一些其他技术，呃，比如学习率排程器。

**Speaker 1:**
>  And of course there is another training to consider

**Speaker 1:**
>  some other techniques, uh, such as the learning rate scheduler.
 所以——所以这又是针对训练开发的问题，

**Speaker 1:**
>  So— so this is, again, for the training developing issue,
 我已经看到，呃，我们确实想要一个模型

**Speaker 1:**
>  so I've already seen, uh, we definitely want to have a model
 来，比如，呃，检查重放，呃，比如，呃，速度。

**Speaker 1:**
>  to, like, uh,
 把本地补全整体处理一下，让模型有更高的概率

**Speaker 1:**
>  check the replay, uh, to, like, uh, speed.

**Speaker 1:**
>  Overall of the local complement to make the model have a higher chance
 达到全局补全，呃，达到良好的泛化点

**Speaker 1:**
>  to reach the global complement to, uh, to reach good generalization points
 在测试数据集上，对吧？

**Speaker 1:**
>  on the test dataset, right?
 但在后期，当模型接近补全时，

**Speaker 1:**
>  But at the later stage, when the model is approaching the complement,
 我们希望对模型进行仔细调校，呃，

**Speaker 1:**
>  then we want to have the model to be tuned carefully, uh,
 用微步来调。

**Speaker 1:**
>  with a micro step.
 所以——所以那样我们就能得到更小的，或者说在下降的学习率，

**Speaker 1:**
>  So— so then we can have a kind of smaller or, like, decreasing learning rate,
 呃，沿着——我是说，我是说，沿着训练迭代。

**Speaker 1:**
>  uh, following— I mean, I mean, along the training iterations.
 好。

**Speaker 2:**
>  Okay.
 对。

**Speaker 1:**
>  Yeah.
 而且其实有一些——一些代码函数，呃，

**Speaker 1:**
>  And there are actually some— some code functions, uh,
 你可以用。

**Speaker 1:**
>  that you can use.
 比如说，你——呃，我是说，你——你肯定可以，比如说，

**Speaker 1:**
>  Say, like, you— uh, I mean, your— you are definitely can, like,
 定义你自己的学习率排程器，呃，

**Speaker 1:**
>  define your own learning rate scheduler, uh,
 然后把它应用到正在执行的模型上。

**Speaker 1:**
>  and then apply it to the performing model.
 对。

**Speaker 2:**
>  Yeah.

**Speaker 1:**
>  But here you're just
 但在这里你只是，呃，用一个简单的预定义数据函数，对吧？

**Speaker 1:**
> , uh, use a
 所以，比如说，这里的线性 LR，

**Speaker 1:**
>  simple predefined data function, right?
 你只要把优化器放到——所以，比如说，

**Speaker 1:**
>  So, like, for the linear LR here,
 你先把模型——模型参数放进去。

**Speaker 1:**
>  you just put the optimizer in the— so, like,
 在——在优化器里，

**Speaker 1:**
>  you first put the model— model parameters.
 然后把这些优化器放到对应的排程器里。

**Speaker 1:**
>  In the— in the optimizer,
 然后这个函数会自动——比如说，呃，

**Speaker 1:**
>  and then put the optimizers in the corresponding scheduler.

**Speaker 2:**
>  And then this function will automatically— like, uh,
 在优化器里调整学习率，对吧？

**Speaker 2:**
>  adjust the learning rate within the optimizer, right?
 对每一次之前的更新都是这样。

**Speaker 2:**
>  For each prior update.
 好。

**Speaker 1:**
>  Okay.
 但再说一次，你得非常小心。

**Speaker 2:**
>  But again, you need to be very careful
 关于——

**Speaker 2:**
>  about
 关于比如说要在哪里应用——

**Speaker 2:**
> —
你好。

**Speaker 1:**
>  About, like, where to apply—
 嗯。

**Speaker 1:**
> Hello.
 所以，我是说，比如在期中考那场活动上，

**Speaker 2:**
>  Yeah.

**Speaker 2:**
>  So, I mean, like, in the midterm event
 我们会有——他们有没有解决一些——解决——

**Speaker 2:**
>  we would have— Are they
 我是说，在编程实践里解决了吗？

**Speaker 2:**
>  solved some— solved—
 比如说，呃，怎么——

**Speaker 2:**
>  I mean, solved in the coding practice?
 我是说，该放在哪里——

**Speaker 2:**
>  Say, like, uh, how to—
 我是说，怎么应用优化器路径。

**Speaker 2:**
>  I mean, where to put—
 对。

**Speaker 2:**
>  I mean, how to apply the optimizer track.

**Speaker 1:**
>  Right.
 对，所以你可以，呃，你的——对吧？

**Speaker 2:**
>  Right,
 我是说，对27课或28课来说，

**Speaker 2:**
>  so you can, uh, your— Right?
 我们在问是否存在文化规律。

**Speaker 2:**
>  I mean, for class 27 or class 28,
 然后，其实这是一个——

**Speaker 2:**
>  we're asking if there's any law of culture.
 优化器规律会被排除在外，对吧？

**Speaker 2:**
>  And then, actually, it's something—
 同样地，当你在尝试，呃，

**Speaker 2:**
>  Law of the optimizer goes out, right?
 应用这套学习标准——呃，

**Speaker 2:**
>  And also similarly, when you're trying to, uh,
 该放在哪里——对，对。

**Speaker 2:**
>  apply the set of learning standard— uh,
 而且这种做法应该在优化器——之后再做——

**Speaker 2:**
>  where to— Right, right.
 我是说，在使用它来，比如，更新之后。

**Speaker 2:**
>  And that way should be done after the optimizer is—
 覆盖所有参数，对吧？

**Speaker 2:**
>  I mean, is used to, like, update.
 呃，不然的话，我们总是会有——

**Speaker 2:**
>  Across all the parameters, right?
 呃，我是说，让优化器——

**Speaker 2:**
>  Uh, otherwise, we're always, like, having the—
 我是说，呃，抱歉，是让排程器

**Speaker 2:**
>  Uh, I mean, having the optimizer—
 在那之后就去改学习率——

**Speaker 2:**
>  I mean, uh, sorry, having the scheduler
 或者说，呃，我会说，是的，

**Speaker 2:**
>  to change the learning rate once that—
 应该提前一步，或者说，提前一个周期，

**Speaker 2:**
>  Or, like, uh, I would say, yeah,
 这样就不会变成那样。

**Speaker 2:**
>  it should be one step or, like, one, one epoch advance,
 对吧？对。

**Speaker 2:**
>  which is that way not become.
 所以，所以就要小心，比如说，

**Speaker 2:**
>  Right? Yeah.
 该怎么运行这个东西。

**Speaker 2:**
>  So, so just be careful about, like,
 好。

**Speaker 2:**
>  how to run this thing.
 嗯。

**Speaker 1:**
>  Okay.

**Speaker 2:**
>  Yeah.

**Speaker 1:**
>  Okay.
 好。

**Speaker 2:**
>  Yeah.
 嗯。

**Speaker 1:**
>  So, for the optimization, uh,
 所以，关于优化，呃，

**Speaker 1:**
>  one more thing, uh, that I want to mention.
 还有一件事，呃，我想提一下。

**Speaker 1:**
>  I mean, still.
 我是说，还是这样。

**Speaker 1:**
>  Focusing on the training stability.
 重点在于训练稳定性。

**Speaker 2:**
>  Okay.
 好。

**Speaker 1:**
>  Uh, just like what I mentioned before.
 呃，就像我之前提到的那样。

**Speaker 1:**
>  So, at the early stage of the network training,
 所以，在网络训练的早期阶段，

**Speaker 1:**
>  we want to have some very large learning rate
 我们希望有一个非常高的学习率，

**Speaker 1:**
>  to have a lot of— To, like, speed.
 这样就能有很多——比如说，速度。

**Speaker 1:**
>  Uh, the possible, uh, local complement, right?
 呃，可能的，呃，本地补全，对吧？

**Speaker 1:**
>  I mean, like, not get trapped by the local complement.
 我是说，不要被本地补全困住。

**Speaker 1:**
>  Uh, but, but again, on the, uh, other hand,
 呃，但是，但是再说一次，呃，另一方面，

**Speaker 1:**
>  when we are having very large. Learning rate,
 当我们有非常高的学习率时，

**Speaker 1:**
>  it actually means the model will change abruptly.
 这其实意味着模型会突然变化。

**Speaker 1:**
>  Like, for the value of the parameters of the model,
 比如说，对模型参数的数值，

**Speaker 1:**
>  it will change significantly.
 会发生显著变化。

**Speaker 1:**
>  So, here we are using this figure as an example.
 所以，这里我们用这张图作示例。

**Speaker 1:**
>  So, so within this figure, um,
 所以，在这张图里，嗯，

**Speaker 1:**
>  each circle is indicating a—
 每个圆圈表示一个——

**Speaker 1:**
>  I mean, it's indicating the support that you have.
 我是说，它表示你所拥有的支持。

**Speaker 1:**
>  The same— I would say the loss value, okay?
 同样的——我会说是损失值，好吗？

**Speaker 1:**
>  And for the middle one,
 至于中间那个，也就是靠近中心的那个圆，

**Speaker 1:**
>  I mean, for the circle that is close to the center,
 意思是它的损失会更低一些。

**Speaker 1:**
>  it means, like, it will have some, uh, much lower loss.
 所以，其实问题——或者，抱歉，我是说，

**Speaker 1:**
>  So, actually, the issue— or, sorry, I mean,
 呃，我是说，呃，我是说，这个优化的目的

**Speaker 1:**
>  the, uh, I mean, the, uh, I mean, the purpose of the, uh, optimization
呃，一个模型，呃，大概可以涵盖

**Speaker 1:**
> Uh, model that can, uh, kind of include
 让富人花费去找到一个中点的成本。

**Speaker 1:**
>  the cost for the rich to find a midpoint.
 让他们承担损失，对吧？

**Speaker 1:**
>  To have their loss, right?
 但我们这里的问题非常大——

**Speaker 1:**
>  But what we're having a very large—
 非常富。

**Speaker 1:**
>  Very rich.
 嗯，我们其实可以说，我是说，

**Speaker 1:**
>  Um, we're actually can say, I mean,
 就像我说的这个黑色的东西。

**Speaker 1:**
>  saying this like this black thing.
 所以它实际上在改变问题。

**Speaker 1:**
>  So it's actually changing the problem.
 所以也许先从左边开始，

**Speaker 1:**
>  So maybe first on the left side,
 然后跳到右边，

**Speaker 1:**
>  and then jump to the right side,
 再来一遍，再来一遍。

**Speaker 1:**
>  and again, and again.
 所以即便它终于是汽车相关的，

**Speaker 1:**
>  So even though it's automotive finally,
 呃，达到最终的最优解决方案，

**Speaker 1:**
>  uh, reach the final optimal solution,
 但仍然不保证，好吗？

**Speaker 1:**
>  but still not guaranteed, okay?
 而且，而且所以在这里我们只是说

**Speaker 1:**
>  And, and so here we're just saying
 开头这件事非常简单。

**Speaker 1:**
>  the beginning very simple thing.
 好，我们只是，呃，

**Speaker 1:**
>  Okay, we're just, uh,
 但如果对应的优化

**Speaker 1:**
>  but what if the corresponding optimization
 要更完整、也更复杂呢？

**Speaker 1:**
>  is much more complete and much more complex?
 好，那么，那我们该怎么做？

**Speaker 1:**
>  Okay, so, so then what should we do?
 所以其实我们想要更新

**Speaker 1:**
>  So actually we want to have the update
 模型参数，让它更稳定一些，

**Speaker 1:**
>  of the model parameters to be more like stable,
 比如说——也就是每一次，

**Speaker 1:**
>  to like maybe— so like each time,
 呃，我们在调用时，任何，呃，变更

**Speaker 1:**
>  uh, we do the call, any, uh, changes
 都要对模型参数进行调整。

**Speaker 1:**
>  of the model parameters.
 但我们想把它稳定下来，

**Speaker 1:**
>  But we want to stabilize it,
 并且防止非常突然的调整

**Speaker 1:**
>  and like prevent a very abrupt adjustment
 针对模型参数的变化。

**Speaker 1:**
>  about the model parameters back.
 我们正在使用的一种技术是

**Speaker 1:**
>  And one technique that we are using
 叫做 momentum。

**Speaker 1:**
>  is called momentum.
 那么，什么是 momentum？

**Speaker 1:**
>  So what is momentum?
 momentum 基本上就是每一次

**Speaker 1:**
>  Momentum is basically that at each time
 当我们在做模型更新时，

**Speaker 1:**
>  when we're doing the model updates,
 我们不只是使用那些梯度

**Speaker 1:**
>  we are not only using the gradients
 也就是我们每次计算出来的那些，

**Speaker 1:**
>  that we calculated at each time,
 还会使用那些梯度

**Speaker 1:**
>  but also use the gradients
 也就是我们在过去阶段计算出来的。

**Speaker 1:**
>  that we can that we calculated over the past times.
 好吗？

**Speaker 1:**
>  Okay?
 所以基本上这意味着每一次

**Speaker 1:**
>  So basically it means that at each time
 我们不只是用梯度

**Speaker 1:**
>  we are not only the gradients
 计算在同一个特定批次上，

**Speaker 1:**
>  calculated for the same particular batch,
 而是把过去所有的历史数据都用上

**Speaker 1:**
>  but we are using the all of the past historical things
 作为参考。

**Speaker 1:**
>  as a reference.
 而且，而且，而且所有这些历史数据

**Speaker 1:**
>  And, and, and so all of those historical things
 实际上会发生很大的、呃，变化，

**Speaker 1:**
>  will actually change very, like, uh,
 而且会很顺畅，对吧？

**Speaker 1:**
>  kind of smoothly, right?
 它们不是可以随时改动的，也不会突然变化。

**Speaker 1:**
>  They are not changeable, changing abruptly.
 对吧？

**Speaker 1:**
>  Right?
 所以当我们在使用的时候。

**Speaker 1:**
>  So when we're using.
 因为突然变化的梯度

**Speaker 1:**
>  Because the abrupt change gradients
 以及那些变化很"滑"的梯度

**Speaker 1:**
>  and also the slippery changing gradients
 加在一起，最终会改善

**Speaker 1:**
>  all together the final improves on,
 比如说，权重平均值

**Speaker 1:**
>  like, the weighted average
 梯度就会相对更稳定。

**Speaker 1:**
>  gradients will be kind of more stable.
 而这其实并不是关于 momentum。

**Speaker 1:**
>  And this is not actually of the momentum.
 所以 momentum，我是说，比如说，

**Speaker 1:**
>  So momentum, I mean, like,
 如果我们直接忽略这个概念

**Speaker 1:**
>  if we just ignore the concept
 呃，我是说，优化这个概念，

**Speaker 1:**
>  of the, uh, I mean, the optimization,
 momentum 也就是字面意义上的 momentum 也就是历史。

**Speaker 1:**
>  momentum also means just the literally momentum means history.
 对吧？

**Speaker 1:**
>  Right?
 所以我们用历史来把更新的梯度平滑化。

**Speaker 1:**
>  So we are using the history to smooth the gradients of the update
 在每一次运行中。

**Speaker 1:**
>  at each run.
 而过去的历史会如何影响当前的更新，

**Speaker 1:**
>  And
 这会受到一个参数 alpha 的影响。

**Speaker 1:**
>  how strong the past history will impact current updates,

**Speaker 1:**
>  this is impacted by a parameter which is alpha.
 所以当你定义随机梯度优化器时，

**Speaker 1:**
>  So when you define the stochastic gradient optimizer,
 呃，让我看看。

**Speaker 1:**
>  uh, let me see.
是的。

**Speaker 1:**
> Yeah.
 那，嗨——

**Speaker 2:**
>  So, hey—
 你是说你们在做 momentum 相关的东西，对吧？

**Speaker 1:**
>  You are having the momentum stuff, right?
 所以你的意思是说，

**Speaker 1:**
>  So you are saying, like,
 它大概是 0.9。

**Speaker 1:**
>  it is like 0.9.
 所以这正好是要把 alpha 设在哪里。

**Speaker 1:**
>  So this exactly where to, like, set the alpha is.
 所以你可以说，我是说，

**Speaker 1:**
>  So you can say, I mean,
 我觉得它相当大。

**Speaker 1:**
>  I think it's pretty large.
 所以它会，比如说，那些白板在——

**Speaker 1:**
>  So it will, like, those blackboard on the—
 我是说，就是，我是说，

**Speaker 1:**
>  I mean, like, I mean, like,
 你在历史里可以设置白板。

**Speaker 1:**
>  you in the history to, like, set the blackboard.
 是的。

**Speaker 2:**
>  Yeah.
 是的。

**Speaker 1:**
>  Yeah.
 嗯，不过当然，有时候，呃，

**Speaker 1:**
>  Um, but of course, uh, sometimes, uh,
 如果有一个相当大的贡献，

**Speaker 1:**
>  having a pretty, uh, large, uh, contribution
 或者说，对 momentum 的权重，

**Speaker 1:**
>  or, like, weight for the momentum
 并不是我的主观选择。

**Speaker 1:**
>  is not, um, very my choice.
 好。

**Speaker 1:**
>  Okay.
 呃，所以当然还有一些其他的，嗯，

**Speaker 1:**
>  Uh, so of course there are some other, um,
 变体会自动调整 alpha。

**Speaker 1:**
>  variants that they automatically adjust the alpha.
 很多模型训练里都是这样。

**Speaker 1:**
>  A lot of the model training.
 所以也许 alpha 可能会，呃，比较大，

**Speaker 1:**
>  So maybe the alpha could be, like, uh, large
 在早期阶段，

**Speaker 1:**
>  in the early stage,
 然后它就变小。

**Speaker 1:**
>  and then it becomes small.
 是的。

**Speaker 2:**
>  Yeah.
 在后期阶段。

**Speaker 1:**
>  In the later stage.
 或者在每一次，它都可以计算缩放——

**Speaker 1:**
>  Or at each time, it can calculate the scaling—
 我是说，呃，我是说，梯度的长度，

**Speaker 1:**
>  I mean, uh, I mean, the length of the gradient
 并且会自动，呃，刷新相应的 alpha。

**Speaker 1:**
>  and automatically, uh, refresh the corresponding, uh, alpha.
 对吧？

**Speaker 1:**
>  Right?
 所以，我是说，这里有不同的，呃，变体，

**Speaker 1:**
>  So, I mean, there are different, uh, variants
 不同的技术。

**Speaker 1:**
>  of the techniques.
 呃，不过，不过，呃，我是说，

**Speaker 1:**
>  Uh, but, but, uh, I mean,
 你永远不会必须，比如说，

**Speaker 1:**
>  you are never going to have to, like,
 把它启动起来，呃，

**Speaker 1:**
>  start it up, uh,
 但我会说，呃，

**Speaker 1:**
>  but I would say, uh,
 它们其实，呃，被很好地记录了，

**Speaker 1:**
>  the they are actually, uh, well noted
 在文件材料里。

**Speaker 1:**
>  in the paperwork.
 好。

**Speaker 2:**
>  Okay.
 所以你不一定在每一次，

**Speaker 1:**
>  So you don't
 都只是去调用它。

**Speaker 1:**
>  necessarily at each time
 所以你不会，比如说。

**Speaker 1:**
>  just call the.
 好。

**Speaker 1:**
>  So you do not, like.
 是的。

**Speaker 2:**
>  Okay.
 呃，是的。

**Speaker 1:**
>  Yeah.
 所以，所以我觉得这可能是，呃，

**Speaker 1:**
>  Uh, yeah.
 就是，我是说。

**Speaker 1:**
>  So, so I think this is probably, uh,
 我是说，我想分享的主要点，

**Speaker 1:**
>  the, I mean.
 是在讲座的第一部分。

**Speaker 1:**
>  I mean, the primary thing that I want to share
 所以我们实际上在用，呃，不同的，呃，技术，

**Speaker 1:**
>  in the first part of the lecture.
 呃，用于这两种——

**Speaker 1:**
>  So we are actually using, uh, different, uh, techniques,
 我是说，既在网络结构内部，

**Speaker 1:**
>  uh, for both the—
 比如神经层面，

**Speaker 1:**
>  I mean, both within the networking structure,
 也包括 meshboard。

**Speaker 1:**
>  like the neural level,
 另外，呃，还有，呃，正态化，

**Speaker 1:**
>  and also meshboard.
 以及，呃，呃，我是说，呃，某种策略，

**Speaker 1:**
>  And also, uh, both, uh, normalization
 比如学习风险分析。

**Speaker 1:**
>  and, uh, uh, I mean, uh, kind of strategy,
 呃，还有——

**Speaker 1:**
>  like learning risk analysis.
 还有这个优化器 momentum，

**Speaker 1:**
>  Uh, and also the—
 用来尝试稳定网络训练，

**Speaker 1:**
>  and also this optimizer momentum
 针对深层神经网络。

**Speaker 1:**
>  to try to stabilize the network training
 然后，然后在这里，就是，比如说，

**Speaker 1:**
>  for the deep neural network.
 我提到过的，用于更新，

**Speaker 1:**
>  And, and here, just, like,
 这个——我是说，呃，用于更高级的版本，

**Speaker 1:**
>  what I have mentioned that for the update
 的优化器，

**Speaker 1:**
>  of the— I mean, uh, for a much more advanced version
 有不同类型的，呃，我是说，

**Speaker 1:**
>  of the optimizer,
 我这边有的优化器。

**Speaker 1:**
>  there are different types of the, uh, I mean,
 好。

**Speaker 1:**
>  that I have optimizers.
 所以有。

**Speaker 1:**
>  Okay.
 通常有一些很好的例子，会进行自适应地改变

**Speaker 1:**
>  So there are.
 随着事物的数量而随学习变化。

**Speaker 1:**
>  Typically some good examples that is adaptively changing
 但是，但是每一次，我会说，比如说，

**Speaker 1:**
>  the learning along the volume of things.
 会有某种自适应的变化。

**Speaker 1:**
>  But, but at each time, I would say, like,
 你，你可以在这里把它看作这种适应，

**Speaker 1:**
>  some kind of adaptive.
 就像是学习风险的数值，

**Speaker 1:**
>  You, you can treat it here, this kind of adaptation
 但也可以把它看作，呃，应用适应，

**Speaker 1:**
>  is like of the learning risk value,
 对应到，呃，优化器的尺度。

**Speaker 1:**
>  but can also be treated as, uh, applied adaptation
 或者，比如说，我是说，呃，我是说，所以用于处理

**Speaker 1:**
>  to the, uh, optimizer scale.
 动量。

**Speaker 1:**
>  Or, like, like, I mean, uh, I mean, so for treatment
 对吧？

**Speaker 1:**
>  of the momentum.
明白了。

**Speaker 1:**
>  Right?
 欢迎来到 Tribe Molotov。

**Speaker 1:**
> Got it.
 呃，来——嘿，各位，

**Speaker 1:**
>  Welcome to Tribe Molotov.
 我们这边有一些文章，

**Speaker 1:**
>  Uh, to—hey, guys,
 所以你们可以试试不同的文章。

**Speaker 1:**
>  we have articles in,
 看看哪一个最合适。

**Speaker 1:**
>  so you can try different articles.
 呃，所以最后——最后一句话

**Speaker 1:**
>  Let's see which one holds best.
 我想说的是，

**Speaker 1:**
>  Uh, so one—one final word
 没有所谓"最佳格式"。

**Speaker 1:**
>  that I want to say is that
 所以，呃，这其实挺棘手的，

**Speaker 1:**
>  there's no best formatter.
 而且每次我们都需要，呃，

**Speaker 1:**
>  So, uh, it's really kind of tricky stuff,
 去判断——我是说，我是说，

**Speaker 1:**
>  and each time we need to, uh,
 这其实算是一种组合。

**Speaker 1:**
>  determine—I mean, I mean,
 呃，所以我们需要找到一个好的组合，

**Speaker 1:**
>  it's really kind of a combination.
 在网络捕获方面，

**Speaker 1:**
>  Uh, so we need to find a good combination
 在这个问题上，以及甚至在数据集上，

**Speaker 1:**
>  over the network capture,
 还有在流程上，

**Speaker 1:**
>  the matter, and also even the data set,
 以及在训练包上。

**Speaker 1:**
>  and also the process,
 对。

**Speaker 1:**
>  and also the training package.
 所以，呃，这真的就两秒钟。

**Speaker 1:**
>  Yeah.
 呃，我们找不到任何一种方法

**Speaker 1:**
>  So, uh, it's really two seconds.
 能把其他所有内容都覆盖到。

**Speaker 1:**
>  Uh, we cannot find a single method
 对。

**Speaker 1:**
>  that is already all of the rest.
 所以，不过每一次，

**Speaker 1:**
>  Yeah.
 我们就试着这么做。

**Speaker 1:**
>  So, but at each time,
 但当你在搜索时，比如说，

**Speaker 1:**
>  we just try doing this.
 网站上，呃，比如你搜 GitHub，

**Speaker 1:**
>  But when you are searching, like,
 会有很多，呃，已发布的代码。

**Speaker 1:**
>  the website, uh, like maybe you search the GitHub,
 呃，那些外列的东西，算是不同的网络，呃，架构，

**Speaker 1:**
>  there are many, uh, published code.
 不管是哪个部分。

**Speaker 1:**
>  Uh, those outliers are kind of like different network, uh, architecture,
 它们大概有，比如说，10 个或 15 个。

**Speaker 1:**
>  whatever section.
 对，就是那些 GitHub 开发者做的。

**Speaker 1:**
>  They have been, like, like 10 or 15.
 对。

**Speaker 1:**
>  Yeah, by those GitHub developer.
 所以我觉得这个——他们也提供了一个很好的参考，比如说，呃，

**Speaker 1:**
>  Yeah.
 哪一个在什么情境下最适用。

**Speaker 1:**
>  So I think this—they also providing a good reference on, like, uh,
 好。

**Speaker 1:**
>  which on whether works best at which scenario.
 对。

**Speaker 1:**
>  Okay.
 所以我觉得你可以休息一下，

**Speaker 1:**
>  Yeah.
 然后在下一场我们可能会介绍一些，呃，

**Speaker 2:**
>  So I think you can take a rest
 网络架构，呃，

**Speaker 2:**
>  and in the next session we'll probably introduce some, uh,
 也就是最近几年真的，呃，很有名的那种。

**Speaker 2:**
>  network architectures, uh,
 好。

**Speaker 2:**
>  that is, like, really, uh, famous in the recent years.
 对。

**Speaker 2:**
>  Okay.
 所以我们会在 8:10 回来。

**Speaker 2:**
>  Yeah.

**Speaker 2:**
>  So we will head back at 8:10.

**Speaker 1:**
>  So when you occasionally see the
 所以当你偶尔看到那个，呃。

**Speaker 1:**
> , uh.

>  又要跑这么多。

>  对。

>  那反正都是从。

>  主要是 C 打印的话，我总不能为什么 C。

>  哈哈哈。

>  我还是 C。

**Speaker 1:**
> Okay, so, uh, let's jump back.
好，那么，呃，我们回到刚才。

**Speaker 1:**
>  Um, so in the first session we're probably talking about, um,
 嗯，所以在第一次会谈里，我们可能会谈到，嗯，

**Speaker 1:**
>  a design tricks, uh, that can be applied
 一些设计技巧，呃，这些可以应用

**Speaker 1:**
> Uh, and
呃，这一部分我们可能会用一些深网架构，

**Speaker 1:**
>  for this part we'll probably use some deep network architectures,
 嗯，它们既强大又稳定，

**Speaker 1:**
>  um, that are both, um, powerful and stable
 在模型训练方面。

**Speaker 1:**
>  in the model training.
 基本上这就是我们拥有的东西——以及一些属性，

**Speaker 1:**
>  And basically something that we have— and some attributes
 我们在架构这一侧已经应用了，

**Speaker 1:**
>  that we have applied on the architecture side,
 以真正提升能力。

**Speaker 1:**
>  to really enhance capability.
 或者说，是为了提升——好。

**Speaker 1:**
>  Or, like, to enhance the— Okay.
 呃，所以第一点，就像我提到的，

**Speaker 1:**
>  Uh, so first one, just like what I mentioned,
 我想确认一下，比如说，

**Speaker 1:**
>  I would like to give confirmation on, like,
 为什么我们要迁移一些更深的网络，

**Speaker 1:**
>  why we are transferring some deeper network,
 或者说，为什么所有的深度学习，呃，技术

**Speaker 1:**
>  or basically why all the deep learning, uh, techniques
 比如基于材料的学习之类的东西，

**Speaker 1:**
>  like the material-based learning and stuff
 都会受到某种动力。

**Speaker 1:**
>  are kind of motivated.
 这是因为我们引入了各种各样的产品，

**Speaker 1:**
>  This is because we have introduced a variety of products
 这——也就是我们的目标，我们只是想

**Speaker 1:**
>  that— which is the aim that we just wanted
 识别为什么要按类别来学习，

**Speaker 1:**
>  to recognize why learning in categories
 通过学习 100 万到 200 万张图像。

**Speaker 1:**
>  by learning over 1 to 2 million images.
 而这件事的关键在于，在这一切之后，

**Speaker 1:**
>  And the thing about this is, after all that,
 所以前五个类别——我的意思是，我已经看到大概五个了。

**Speaker 1:**
>  so the top five categories— I mean, I already saw, like, five.
 也就是说，嗯，我觉得前五个

**Speaker 1:**
>  Which is, like, um, so I think the top five
 传递错误的是 K1 和图像，

**Speaker 1:**
>  transmitted error in is that K1 and image,
 然后——我的意思是，模型的每一个 K1

**Speaker 1:**
>  then— I mean, every K1 of the model
 都会对五个类别做预测。

**Speaker 1:**
>  will make the prediction of five categories.
 如果基础真实类别在这五个预测范围内，

**Speaker 1:**
>  And if the ground truth category is within the five categories predicted,
 那它就会被标记为正确。

**Speaker 1:**
>  then it will mark as correct.
 然后是前五个。

**Speaker 1:**
>  And then the top five.
 目前的错误是，比如在这五个里，

**Speaker 1:**
>  The current error is that
 有一个出现在所有测试数据中，

**Speaker 1:**
>  for, like, five of them,
 也就是——我的意思是，在——在它们当中

**Speaker 1:**
>  one is among all of the tested data,

**Speaker 1:**
>  for— I mean, among— I mean, among them
 对每个样本来说，前五个预测类别

**Speaker 1:**
>  for each sample,
 都不属于基础真实类别。

**Speaker 1:**
>  the top five prediction categories
 好。

**Speaker 1:**
>  and none of them is belonging to the ground truth category.
 呃，是的，为了澄清一下，这个术语是，呃，

**Speaker 2:**
>  Okay.
 而且我们其实想要一个能够，比如说，

**Speaker 1:**
>  Uh, yeah, so just so clarify, this term is, uh,
 呃，你知道，把相似的知识，

**Speaker 1:**
>  and we actually want to have model that can, like,
 比如在，嗯，比如说，做，呃，

**Speaker 1:**
>  uh, you know, make the, uh, make similar knowledge,
 我的意思是，做得比人类好得多。

**Speaker 1:**
>  like, in, um, the, like, do, uh,
 而且实际上，当我们——虽然有时并不完全正确，

**Speaker 1:**
>  I mean, do a much better than human.
 那种推进势头——而且，呃，

**Speaker 1:**
>  And actually, when we're— even though sometimes not completely correct,
 对某些变量最好的表达形式，

**Speaker 1:**
>  the momentum that— And also, uh,
 即使这些东西已经被应用过了，

**Speaker 1:**
>  the best form for some variables,
 人们也意识到，我们仍然无法显著提升

**Speaker 1:**
>  even though those things have already been applied,
 产品质量。

**Speaker 1:**
>  people realize that we still cannot significantly improve
 然后接下来，我们会朝一个方向去应用它们，

**Speaker 1:**
>  the quality of product.
 比如如何优化网络架构。

**Speaker 1:**
>  And once then, then one direction will be applying them,
 对。

**Speaker 1:**
>  like, how to refine the network architecture.

**Speaker 1:**
>  Right.
 所以——

**Speaker 1:**
>  So
 所以这算是，呃，某种表现方面的，呃，某种表现，

**Speaker 1:**
> —
 呃，已经被应用过了。

**Speaker 1:**
>  So this is, uh, some, like, some, some performance,
 所以这已经意味着我们已经用过了。

**Speaker 1:**
>  uh, that has been applied.

**Speaker 1:**
>  So it already means that we have. Used.
好。行。呃，这样可以吗？

**Speaker 1:**
> Okay. Fine. Uh, shall that work?
 也许用8层，我一直都喜欢这样。

**Speaker 1:**
>  Maybe 8 layers that I always like.
 呃，25%还是15%之类的？

**Speaker 1:**
>  Uh, 25% or like 15%?
 然后通过增大模型，

**Speaker 1:**
>  And by increasing the model,
 到大概1——我是说，

**Speaker 1:**
>  to like 1— I mean,
 更大很多层？好。

**Speaker 1:**
>  so much larger layers? Okay.
 性能提升没那么明显。

**Speaker 1:**
>  Performance improvement is not that clear.
 好，所以——我是说，

**Speaker 1:**
>  Okay, so— I mean,
 我们目前会把这个降下来，

**Speaker 1:**
>  we'll currently reduce this one,
 但在那之前我们会，呃，

**Speaker 1:**
>  but before that we will, uh,
 再聊剩下的部分。

**Speaker 1:**
>  we'll talk about the rest.
 所以你可以看到最大的——

**Speaker 1:**
>  So you can see that the largest—
 好，所以最大的——呃，

**Speaker 1:**
>  Okay, so the largest— uh,
 我是说，我是说，

**Speaker 1:**
>  I mean, I mean,
 我们拥有的最深层数量——

**Speaker 1:**
>  the deepest number of layers that we— that we have
 在30%共振之前。

**Speaker 1:**
>  before 30% resonance.
 在那之前，好，在那之前，

**Speaker 1:**
>  Before, okay, before it,
 大概是20或者90，对吧？

**Speaker 1:**
>  it's like 20 or like 90, right?
 那我们为什么不试点更高的，

**Speaker 1:**
>  So why didn't we try something more,
 比如30或者50？

**Speaker 1:**
>  like maybe like 30 or 50?
 这是因为即使我们在增加网络深度，

**Speaker 1:**
>  This is because even though we're increasing the depth of network,
 即使我们应用了不同的技术，

**Speaker 1:**
>  even though we have applied different techniques,
 性能仍然不好。

**Speaker 1:**
>  performance is still not good.
 好，所以模型——

**Speaker 1:**
>  Okay, so the model—
 我是说，让模型变得

**Speaker 1:**
>  I mean, it's very hard to make the model
 完全、看起来训练过的效果非常难。

**Speaker 1:**
>  to be completely and seemingly trained.
 而且即使我们已经应用了这些技术，

**Speaker 1:**
>  And even though we have applied the techniques,
 也没那么难。

**Speaker 1:**
>  it's not that hard.
 然后我们还需要考虑其他一些角度。

**Speaker 1:**
>  And then we need to consider some other perspectives.
 好。

**Speaker 1:**
>  Okay.
 嗯，我是说，这些模型在——你——

**Speaker 1:**
>  Um, and I mean, all of these models in— you—
 你可以做类似RMX的东西，呃，

**Speaker 1:**
>  you can do something like RMX, uh,
 我是说，因为这是由客户设计的。

**Speaker 1:**
>  I mean, because this is designed by the client.
 好。

**Speaker 1:**
>  Okay.
 这是客户学习。

**Speaker 1:**
>  It's customer learning.
 而且，嗯，你知道，

**Speaker 1:**
>  And also, um, you know,
 而且即使我们在测试。

**Speaker 1:**
>  and also, even though we test.
 所以会涉及不同类型的那些网络因素。

**Speaker 1:**
>  So different types of those network factors.
 但性能仍然不好。

**Speaker 1:**
>  Still, performance is not good.
 我是说，性能有点饱和了。

**Speaker 1:**
>  I mean, performance is kind of saturated.
 好。

**Speaker 1:**
>  Okay.
 而且，比如说，

**Speaker 1:**
>  And also, like for example,
 除此之外，我是说，

**Speaker 1:**
>  except for that, I mean,
 我不会，呃，把它们全部都提到。

**Speaker 1:**
>  I will not, uh, mention all of them.
 好。

**Speaker 1:**
>  Okay.
 呃，但——但只有在逐步——

**Speaker 1:**
>  Uh, but
 我是说，共振被应用之后，

**Speaker 1:**
> — but only after the gradual—
 我们才能看到一些新的、新的点。

**Speaker 1:**
>  I mean, the resonance is applied,
 那么，呃，这个的主要想法是什么，

**Speaker 1:**
>  we can see some new, new points.
 共振？

**Speaker 1:**
>  So what's the main idea of the, uh,
 所以就像我们之前提到的，

**Speaker 1:**
>  resonance?
 嗯，因为网络太深了，对吧？

**Speaker 1:**
>  So just like we have mentioned before,
 所以大脑——

**Speaker 1:**
>  um, because of the network, it's so deep, right?
 不管我们用哪些技术，

**Speaker 1:**
>  So the brain is—
 大脑都在进行计算。

**Speaker 1:**
>  no matter what the techniques are applied to us,
 或者把它映射到第一层细胞，

**Speaker 1:**
>  the brain is that is calculating it.
 所以它们很小。

**Speaker 1:**
>  Or like mapping it to the first cell layers,
 好。

**Speaker 1:**
>  so they are small.
 然后我们想看看是否——

**Speaker 1:**
>  Okay.
 为什么我们没能创建一条路径

**Speaker 1:**
>  And then we want to see if—

**Speaker 1:**
>  why didn't we can create a path
 能直接把梯度计算回去

**Speaker 1:**
>  that can
 从损失那里？

**Speaker 1:**
>  directly calculate the gradient back
 我是说，从最深的那一层

**Speaker 1:**
>  from the loss?
对。

**Speaker 1:**
>  I mean, from the deepest layer
 而且，而且，而且这个想法——我是说，

**Speaker 1:**
> Right.
 这有点直观，对吧？

**Speaker 2:**
>  And, and, and this idea of— I mean,
 因为，呃，它非常类似于

**Speaker 2:**
>  it's kind of intuitive, right?
 那些浅层的，

**Speaker 2:**
>  Because, uh, it is very similar
 因为对于浅层的，嗯，

**Speaker 2:**
>  to the shallow ones,
 我是说，我们可以有排序的人，对吧？

**Speaker 2:**
>  because for the shallow ones, um,
 呃，我是说，像这种，嗯，

**Speaker 2:**
>  I mean, we can have ranked people, right?
 一些非常短的，呃，梯度相关链。

**Speaker 2:**
>  Uh, I mean, like this kind of, um,
 好吗？

**Speaker 2:**
>  some very short, uh, gradient correlation chain.
 但是，但是当然，我不会说

**Speaker 2:**
>  Okay?
 我们应该去玩那种，比如把它们连接起来

**Speaker 2:**
>  But, but of course, I will not say
 那个——我是说，我是说，把它们连接起来

**Speaker 2:**
>  that we should be playing, like, connecting
 把浅层最深的层连接起来。

**Speaker 2:**
>  the— I mean, I mean, connecting
 我是说，我不是在这么说，

**Speaker 2:**
>  the deepest layers of the shallow.
 但这个就是那种，真的很极端的。

**Speaker 2:**
>  I mean, I'm not saying that,
 在深度层面上。

**Speaker 2:**
>  but this is the one, like, really extreme.
 所以一旦我们能有——

**Speaker 2:**
>  In depth of it.

**Speaker 2:**
>  So once we can have—
 所以我们并没有去除那个。

**Speaker 2:**
>  So we are not removing
 我是说，深层网络，

**Speaker 2:**
>  the.
 而只是创建一个单独的任务。

**Speaker 2:**
>  I mean, the deep network,
 它可以直接传递梯度

**Speaker 2:**
>  but just the creating a separate task.
 从最深的层到最浅的层。

**Speaker 1:**
>  That can directly transmit the gradient
 所以在那种情况下，我们可以维持。

**Speaker 1:**
>  from the deepest layer to the shallow layer.
 规模。

**Speaker 1:**
>  So in that case, we can maintain.
 呃，我是说，呃，我是说，呃，

**Speaker 2:**
>  The scale.
 我是说，参数的规模，各位。

**Speaker 1:**
>  Uh, I mean, uh, I mean, uh,
 好吗？

**Speaker 1:**
>  I mean, the scale of the parameters, guys.
 在正常——我是说，在合理的速度下。

**Speaker 2:**
>  Okay?
 好吗？

**Speaker 1:**
>  In a normal— I mean, in a reasonable rate.
 但是，但是当然，我们并没有。

**Speaker 2:**
>  Okay?
 那样。

**Speaker 1:**
>  But, but of course, we're not.
 计算机，是的，但我们可以试着说，

**Speaker 1:**
>  That way.
 我们是否能创建多个块

**Speaker 1:**
>  Computer, yes, but we can try to say,
 好，比如说对于深层网络

**Speaker 1:**
>  whether we can creating several blocks
 我们可以把不同的层组合起来

**Speaker 1:**
>  okay so like for the deep network
 作为一个块。

**Speaker 1:**
>  we can combine like different layers
 而且，而且对每个块我们都可以应用

**Speaker 1:**
>  as a block.
 这种，呃，连接。

**Speaker 2:**
>  And, and each block we can apply
 所以基本上，把块的输出连接起来

**Speaker 2:**
>  such kind of, uh, connection.
 直接回到块的初始那些。

**Speaker 2:**
>  So basically, connecting the output of the block
 好。

**Speaker 2:**
>  directly back to the initial ones of the block.
 而这其实是一个非常——

**Speaker 1:**
>  Okay.
 我是说，最内在的理念

**Speaker 2:**
>  And this is actually a very—
 关于合理学习。

**Speaker 2:**
>  I mean, the most intrinsic idea
 所以在那种情况下，正在计算的那个网络

**Speaker 2:**
>  about the reasonable learning.
 在其中——我是说，就像那一切

**Speaker 1:**
>  So in that case, the network that is calculating
 都在块里处理，

**Speaker 1:**
>  within the— I mean, like all of that
 本质上是在学习它为什么会预测

**Speaker 1:**
>  is processing in the block,

**Speaker 1:**
>  is essentially learning the reason it's predicting
 相对于初始块的输入而言的一个合理性。

**Speaker 1:**
>  a reasonable with respect to the initial block inputs.
 好吗？

**Speaker 2:**
>  Okay?
 所以你可以拿这个来说。

**Speaker 2:**
>  So you can take this one.
 所以你有一个输入是 x，对吧？

**Speaker 2:**
>  So you have input which is x, right?
 你有一个实际的任务，它直接连接

**Speaker 2:**
>  You have an actual task that is directly connecting
 这个 x 到最终的块输入。

**Speaker 2:**
>  this x to the final block input.
 而这个叫做 x。

**Speaker 1:**
>  And this is called x.
 我不知道。

**Speaker 1:**
>  I don't know.
 不，抱歉。

**Speaker 1:**
>  No, sorry.
 好吗？

**Speaker 1:**
>  Okay?
 然后你只是使用这个网络

**Speaker 2:**
>  And then you are just using the network
 来预测残余。

**Speaker 2:**
>  to predict the residue.
 也就是 f(x)。

**Speaker 1:**
>  Which is f of x.
 然后输出会直接是 f(x)

**Speaker 2:**
>  And then the output will be directly f of x
 对应 x。

**Speaker 2:**
>  for x.
还有另一条路径，

**Speaker 1:**
> There is another path,
 而这条路径是错的。

**Speaker 1:**
>  and this is the wrong path.
 这叫做网膜工作。

**Speaker 1:**
>  And this is called retinal work.
 所以我知道这个，呃，非常——

**Speaker 1:**
>  So I know this is, uh, very—
 那我就给你一些其他的概念想法。

**Speaker 1:**
>  so let me just give you some other conceptual ideas.
 比如说，每次你在写新代码的时候，好吗，

**Speaker 1:**
>  Say, like, at each time when you're writing a new code, okay,
 你认为写代码或读代码

**Speaker 1:**
>  what you consider writing or reading code
 完全从零开始自己来做，

**Speaker 1:**
>  completely from scratch by yourself,
 或者你先启动一个代码仓库，然后——

**Speaker 1:**
>  or
 随便哪个标准仓库，再做一些小改动——

**Speaker 1:**
>  you are first starting a code repo and then—
 那到底是哪一个？

**Speaker 1:**
>  any standard repo, and make some slight modification—
 我的意思是，两种方式都挺好用的，

**Speaker 1:**
>  so which one?
 但到底哪一个能省最多时间？

**Speaker 1:**
>  I mean, both ways could work pretty good,
 这是分开的，对吧？

**Speaker 1:**
>  but which one will save the most time?
 因为你只是做了一些改动，

**Speaker 1:**
>  That is separate, right?
 而这个可能非常微小，

**Speaker 1:**
>  Because you're just making some modification,
 你也不需要浪费太多时间

**Speaker 1:**
>  and this could be very tiny,
 去构建别人已经做过的东西。

**Speaker 1:**
>  and you do not need to waste much of the time
 而且你应用到的大多数情况都没问题；

**Speaker 1:**
>  on building something that has already done by others.
 其余的部分是由你创建的，对吧，

**Speaker 1:**
>  And the most cases that you apply, it is okay;
 它是由这种类型的部分来固定的。

**Speaker 1:**
>  the rest of it, which is created by you, right,

**Speaker 1:**
>  which is fixed by this type of part.
 而所有路径都会按相同的方式计算。

**Speaker 1:**
>  And all of
 另外，因为你想学习的东西

**Speaker 1:**
>  the paths will be calculated as identical.
 本来就是在自然地创建——我是说，

**Speaker 1:**
>  And also, since the thing that you are trying to learn
 那种数值其实都挺小的，对吧？

**Speaker 1:**
>  is naturally creating— like, I mean,
 然后关于梯度、更新，

**Speaker 1:**
>  those kind of values are like pretty small, right?

**Speaker 1:**
>  And then for the gradients, updates,
 我们不会指望梯度会非常大

**Speaker 1:**
>  we will not expect the gradient to be so large
 对于网络梯度来说。

**Speaker 1:**
>  for the network gradients.
 对吧？

**Speaker 1:**
>  Right?
 因为大多数都会——

**Speaker 1:**
>  Because most of them will be—
 我是说，主要部分会被传回去

**Speaker 1:**
>  I mean, I mean, the primary part will be transmitted back
 通过这个 x 的标识部分来引导训练

**Speaker 1:**
>  through this x identity part to guide the training
 对应——对应之前那部分，对吧？

**Speaker 1:**
>  of the— of the earlier part, right?
 那么，我们认为我们不需要

**Speaker 1:**
>  Now, so we believe that we do not need
 对参数做非常大的改动

**Speaker 1:**
>  to have a very heavy modification of the parameters
 在内层之内。

**Speaker 1:**
>  within the within layers.
 这样我们就能确保模型预测

**Speaker 1:**
>  So that we can ensure the model prediction
 能够非常准确。

**Speaker 1:**
>  could be really accurate.
 所以这里就是我们一些不同的方法

**Speaker 1:**
>  And so here's our just, like, different ways
 来做残余设计，

**Speaker 1:**
>  of the residual design,
 也就是说当你在连接——

**Speaker 1:**
>  which means that when you are connecting—
 我是说，因为你有不同的深度学习技术

**Speaker 1:**
>  I mean, because you have different deep learning techniques
 需要去使用，对吧？

**Speaker 1:**
>  that you have to use, right?
 你也会发展出专业化，

**Speaker 1:**
>  You have professionalization developed,
 还有代码该应用在哪里，

**Speaker 1:**
>  and also where to apply the code,
 该把这种专业化应用到哪里，对吧？

**Speaker 1:**
>  where to apply this specialization, right?
 以及如何实现这种远程连接，

**Speaker 1:**
>  And also how to realize this remote connection,
 以及是否可以做专家级的改动——

**Speaker 1:**
>  and whether an exp
 我是说，应该在这次额外操作之后再应用。

**Speaker 1:**
> ert modification could be—
 好，所以有不同的操作。

**Speaker 1:**
>  I mean, it should be applied after this additional operation.
 但我是说，要说明这一点非常难。

**Speaker 1:**
>  Okay, so there are different operations.
比如说，哪一个是——

**Speaker 1:**
>  But I mean, it's very hard to justify
 不。

**Speaker 1:**
> Like, which one is—
 你说。

**Speaker 2:**
>  No.
 比如说，我们在——上的服务——

**Speaker 1:**
>  Go ahead.
 它就和我们一起在一起，

**Speaker 2:**
>  Like, our service on the—
 我们观察到这个原始的是 8，

**Speaker 2:**
>  It's right along with us,
 呃，可能，呃，就是，嗯，某种表现很好的东西

**Speaker 2:**
>  we observe that this original one is 8,
 在那个阶段，但后来我们发现

**Speaker 2:**
>  uh, maybe, uh, just, um, something that is good
 这是一种全线程写好的版本

**Speaker 2:**
>  at the stage, but later we found
 算是更偏好的。

**Speaker 2:**
>  that this is a kind of full thread written version
 因为这其实非常，嗯，非常简单，

**Speaker 2:**
>  is kind of preferred.
 而且很直观，

**Speaker 2:**
>  Because this is actually very, um, very simple,
 到最后也就是一个简单的加法，对吧？

**Speaker 2:**
>  and very intuitive,
 因为对于原始的那个，显然

**Speaker 2:**
>  and at the very end it's just a simple addition, right?
 对前两个我们仍然需要代入一些值

**Speaker 2:**
>  Because for the original one obviously
 在这次加法之后的运算。

**Speaker 2:**
>  for the first two we still need to apply some value
 这就决定了对身份测试来说

**Speaker 2:**
>  operations after this addition.
 好，对身份测试。

**Speaker 2:**
>  It determines that for the identity test
 梯度校准应该是那种

**Speaker 2:**
>  okay for the identity test.
 会因为这个值而受到影响的。

**Speaker 2:**
>  The gradients calibration should be like
 所以自然值会被带偏，对吧？

**Speaker 2:**
>  could be impacted because of this value.
 然后身份那部分就不完全是那样。

**Speaker 2:**
>  So naturally value will be derailed, right?
 身份。

**Speaker 2:**
>  And then the identity piece is not exactly.
 好。

**Speaker 2:**
>  The identity.
 嗯。

**Speaker 2:**
>  Okay.
 所以这个全线程加法，呃，

**Speaker 2:**
>  Yeah.
 我的意思是，它是偏好的，

**Speaker 2:**
>  So this full thread addition, uh,
 并且它会影响镜像逻辑和随机顺序。

**Speaker 2:**
>  I mean, is preferred,
 好。

**Speaker 2:**
>  and it affects mirrors logic and the random order.
 那接下来我们要做什么

**Speaker 2:**
>  Okay.

**Speaker 2:**
>  And then what are we going to do
 就是把所有区块都算一遍

**Speaker 2:**
>  is our simple just to
 这样你就能看到，只是看一下

**Speaker 2:**
>  calculating all of the blocks
 中间和右边那个。

**Speaker 2:**
>  so you can see that just to take a look
 中间那个我们多了 34 层。

**Speaker 2:**
>  at the middle and right one.
 一起计算，对吧？

**Speaker 2:**
>  So for the middle one we have 34 layers more.

**Speaker 2:**
>  To calculate together, right?
 而在这个 34 个随机版本里，我们有一些语音检测。

**Speaker 2:**
>  And for the
 好。

**Speaker 2:**
>  34 random version we have some speech detection.
 所以如果你只是忽略检测器，好吗，

**Speaker 2:**
>  Okay.
 从最开始的输入开始

**Speaker 2:**
>  So if you're just ignoring the detector, okay,
 到最终输出。

**Speaker 2:**
>  just starting from the very initial input
 然后只看身份文本。

**Speaker 2:**
>  to the final output.
 好。

**Speaker 2:**
>  And just looking at the identity text.
 你可以看到它们全部都有点直接连接起来。

**Speaker 2:**
>  Okay.
 嗯。

**Speaker 2:**
>  You can see that all of them kind of connect directly.
 所有的身份。

**Speaker 1:**
>  Yeah.
 好。

**Speaker 2:**
>  All identities.
 然后再到最后。

**Speaker 1:**
>  Okay.
 但当然，这并不是理想的身份

**Speaker 1:**
>  And then coming to the final.
 因为这里有一些类似最大汇总的运算。

**Speaker 2:**
>  But of course this is not ideally the identity
 最后那个。

**Speaker 2:**
>  because there are some like max pooling operations.
 所以这就允许身份。

**Speaker 2:**
>  The final one.

**Speaker 2:**
>  So that permits identity.
 但即便如此，再说一次，嗯，

**Speaker 2:**
>  But still, again,
 但也许只是考虑颜色相同的区块，

**Speaker 2:**
>  yeah,
 其实就是这样，然后我的意思是

**Speaker 2:**
>  but maybe just considering the blocks of the same color,
 比如在每个点上颜色会变化

**Speaker 2:**
>  it's actually just so after I mean
 这意味着我们在应用某种最大汇总运算

**Speaker 2:**
>  so like at each point the color changes
 来改变它们的空间大小。

**Speaker 2:**
>  it means that we're applying some max pooling operation
 好。

**Speaker 2:**
>  to change the spatial size of them.
 嗯。

**Speaker 1:**
>  Okay.

**Speaker 2:**
>  Yeah.
 所以，所以。

**Speaker 2:**
>  So
 比如每隔三个区块，也就是六层之后，

**Speaker 2:**
>  so.

**Speaker 2:**
>  Like for every three blocks, like for the six layers,
 这个身份会比较稳定，对吧？

**Speaker 2:**
>  okay, this ident

**Speaker 2:**
> ity that is is kind of consistent, right?
好的。

> 那我就建议你把
 嗯。

**Speaker 2:**
>  Okay.
 好的。

**Speaker 1:**
>  Yeah.
 但另一个问题是，比如说，

**Speaker 2:**
>  Okay.

**Speaker 1:**
>  But another question is, like,
 为什么残余学习真的有效？

**Speaker 1:**
>  why is residual learning really work?
 所以，从概念上来说，好吧，

**Speaker 1:**
>  So, like, conceptually, okay,
 我们其实只是做一些增强，

**Speaker 1:**
>  so we're actually just making some augmentation,
 但残余学习为什么有效，

**Speaker 1:**
>  but
 从增强的角度来看呢？

**Speaker 1:**
>  what is the reason that residual learning works
 这其实是因为梯度可以被传递回去，

**Speaker 1:**
>  from the augmentation perspective?
 也就是传到主更新，

**Speaker 1:**
>  This is actually because the gradient can be transmitted back
 来自两种模式。

**Speaker 1:**
>  to the, I mean, to the primary update
 好的。

**Speaker 1:**
>  from two patterns.
 来自两种模式。

**Speaker 2:**
>  Okay.
 一个是身份模式，

**Speaker 1:**
>  From two patterns.
 另一个方式就是跟随它。

**Speaker 1:**
>  One is the identity pattern,
 所以，我想说的是，

**Speaker 1:**
>  and the other way is just following that.
 比如说，对于——

**Speaker 1:**
>  So, but what I'm saying is that
 那我们就先看这个。

**Speaker 1:**
>  say, like, for the—
 所以就以这个点的梯度为例，

**Speaker 2:**
>  So let's just take this one.
 在一个层面上，好吗？

**Speaker 1:**
>  So just taking the gradient at this point,
 所以一方面，这其实是——

**Speaker 1:**
>  at one level, okay?
 我的意思是，这一部分的输出是由

**Speaker 1:**
>  So on one hand, so this is actually—
 对人工工作的加法实现的，

**Speaker 1:**
>  I mean, the output of this part is realized
 以及这个身份任务。

**Speaker 1:**
>  by the addition for both the human work
 好吗？

**Speaker 1:**
>  and also this identity task.
 那当我们在计算梯度时，

**Speaker 1:**
>  Okay?

**Speaker 2:**
>  And when we're calculating the gradients,
 也应该从两种模式中进行因式分解。

**Speaker 2:**
>  it should also be
 所以这时我们要考虑的是，好吧，

**Speaker 2:**
>  factored in from the two patterns.
 这两者中任何一个会接收梯度，

**Speaker 2:**
>  So then what we're considering at this point, okay,
 来自这一层，以及被直接传递的梯度，

**Speaker 2:**
>  either of those receive the gradients,
 沿着这条 sentence path。

**Speaker 2:**
>  from this layer and also the gradients directly transmitted
 所以这就意味着身份——

**Speaker 2:**
>  along this sentence path.
 我的意思是，这一点的梯度

**Speaker 2:**
>  So it happens so that means the identity—
 也会被接受。

**Speaker 2:**
>  I mean, it means the gradients at this point
 而从这个身份通道传递的梯度

**Speaker 2:**
>  are also accepted.
 的尺度是合理的。

**Speaker 1:**
>  And the gradient transmitted from this identity pass
 所以它可以确保在浅层的模型

**Speaker 1:**
>  is at a reasonable scale.
 会以合理的尺度更新，对吧？

**Speaker 2:**
>  So it can ensure the model at shallow layers
 梯度。

**Speaker 2:**
>  are updated with a reasonable scale, right?
 好的。

**Speaker 1:**
>  Gradients.
 所以这是为了确保所有的网络

**Speaker 2:**
>  Okay.
 都能有效地更新。

**Speaker 2:**
>  So this is to, like, ensure all of the networks
 好的。

**Speaker 2:**
>  can be updated effectively.

**Speaker 1:**
>  Okay.
 但问题是——这个问题是为什么——

**Speaker 2:**
>  But the question— this is the question that why is—
 为什么残余学习是唯一的方法，

**Speaker 2:**
>  why is residual learning is the only way
 来引入这些实际的梯度映射？

**Speaker 2:**
>  to introduce
 当然不是。

**Speaker 2:**
>  this actual gradient maps?
 对吧？

**Speaker 1:**
>  Of course not.
 而这其实是可以被诱导引入的。

**Speaker 2:**
>  Right?
 呃，可能在 inception 里。

**Speaker 1:**
>  And this is actually something that can be induced.
 不。

**Speaker 2:**
>  Uh, maybe in the inception.
 所以其实，inception 或其他——

**Speaker 1:**
>  No.
 或者一些更早的工作，确实会引入

**Speaker 2:**
>  So actually, inception or some other—
 一些实际的梯度，但不是从身份路径来的。

**Speaker 2:**
>  or some earlier works, they indeed introduce

**Speaker 2:**
>  some actual gradients, but not from the identity path.
其实——没有所谓的辅助路径。

**Speaker 1:**
> It's actually— there is nothing called an auxiliary path.

**Speaker 1:**
>  So gaining the
 所以在一个层级获得患者数量，以及在网络中获得 50 层深度，

**Speaker 1:**
>  patient at one level, and
 我们不只是使用网络的最终输出。

**Speaker 1:**
>  gaining 50 layer depths in network,

**Speaker 1:**
>  we're not only using the final outputs of the network.
 在识别过程中，我们也会使用从层中间抽取的中间重复，

**Speaker 1:**
>  For the recognition, we
 并用这些中间重复生成一个子分支。

**Speaker 1:**
> 're also using the intermediate repetition extracted in the middle of the layers,
 工作重复。

**Speaker 1:**
>  and generating a sub-branch using those intermediate repetition.
 然后还有我们实际的损失计算，以及回追追踪。

**Speaker 1:**
>  Work repetition.
 好，所以这就叫辅助。

**Speaker 1:**
>  And then there's our actual loss calculating and tracing back.
 你是什么意思？

**Speaker 1:**
>  Okay, so this is called auxiliary.

**Speaker 1:**
>  What do you mean?
 所以如果我们只是——

**Speaker 1:**
>  So if we just
 好，所以我不确定这是否足够清楚。

**Speaker 1:**
> —
 但只要沿着这一侧走，好吗？

**Speaker 1:**
>  Okay, so I'm not sure if that's enough clarity.
 所以从这个区块开始，穿过绿色、绿色、绿色、绿色。

**Speaker 1:**
>  But just following this side, okay?
 我会在最末端涂一下，好吗？

**Speaker 1:**
>  So from this block through green, green, green, green.
 这就是网络分支。

**Speaker 1:**
>  I'll paint on the very end, okay?
 好，这是用来计算梯度的长门。

**Speaker 1:**
>  This is the net branch.
 但如果——好，比如说，在——在这里，清楚吗？

**Speaker 1:**
>  Okay, this is the long hatch to calculate the gradients.

**Speaker 1:**
>  But what if— okay, say, like, at— at this, clear?
 好，我把这一层的输出输入到一个独立分支里。

**Speaker 1:**
>  Okay, I'm using the output of this layer into a separate branch.
 用于识别。

**Speaker 1:**
>  For the recognition.
 然后就是我们实际的梯度采集，对吧？

**Speaker 1:**
>  And then it's our actual gradient capture, right?
 而这个梯度可以从这条路径回传到梯度采集。

**Speaker 1:**
>  And this gradient can be added back to the gradient capture from this path.
 并把所有的输入合在一起放到尾端。

**Speaker 1:**
>  And the all-submitted together to the tail.

**Speaker 1:**
>  And again,
 再说一次，在这一层，梯度——我是说，输出用于分离预测。

**Speaker 1:**
>  at this layer,

**Speaker 1:**
>  the gradient— I mean, the output is used to separate prediction.

**Speaker 1:**
>  And the gradient
 而且梯度也可以再次回传到从这个长的那里计算的梯度。

**Speaker 1:**
>  can again be add
 并再次输入全部。

**Speaker 1:**
> ed back toward the gradient calculated from this long.

**Speaker 1:**
>  And the all-submitted again.

**Speaker 1:**
>  And the addition

**Speaker 1:**
>  of the gradient

**Speaker 1:**
>  calculated from the auxili

**Speaker 1:**
> ary path is

**Speaker 1:**
>  the way to ensure
 从辅助路径计算的梯度的总和，是用来确保被传回到非常浅层的层的梯度来源。

**Speaker 1:**
>  the gradients that

**Speaker 1:**
>  are transmitted back to a very shallow layers are original screen.
 为了确保它们——好，所以这就叫辅助。

**Speaker 1:**
>  To ensure that they
 还有其他术语叫 modulus。

**Speaker 1:**
> — okay, so this is called auxiliary.

**Speaker 1:**
>  And there are other terms which are called modulus.

**Speaker 1:**
>  So modulus is comput

**Speaker 1:**
> ed as a transmission of the auxiliary
 modulus 的计算方式是基于辅助的传递，因为在辅助这里，我们通常认为这里所有分支的路径目标是一样的。

**Speaker 1:**
>  because for the auxiliary we typ
 比如说，如果这是识别，那它就永远是识别。

**Speaker 1:**
> ically assume that the path objective for all branches here are the same.
 而且必须通过允许网络来实现。

**Speaker 1:**
>  Like, if this is recognition, then it's always recognition.
 但实际上，它其实是被动的。

**Speaker 1:**
>  And it has to be by allowing the network.
 我是说，它是中性的。

**Speaker 1:**
>  But so actually it's actually, uh, passive.
 但在多路径模式下，它可以并行进行。

**Speaker 1:**
>  I mean, it's neutral.
 所谓并行，就是我们可以默认生成。

**Speaker 1:**
>  But on the multi-path, it can be done in parallel.
 而说到多路径，

**Speaker 1:**
>  Parallel is that we can by default generate.
 我们可以应用更多实际的训练目标，好吗？

**Speaker 1:**
>  And by saying the multi-path,
 比如说对于识别，

**Speaker 1:**
>  we can apply more actual training objectives, okay?
我可以举个例子，比如说，必须让"参与认可"被取消。

**Speaker 1:**
>  Say like for the recognition,

**Speaker 1:**
> I can definitely have to have the participation recognition lost as an example,
 但同时我们也说，可以应用一些自我监督的任务。

**Speaker 1:**
>  but at the same time we
 比如说，一个例子是：给一个别名，

**Speaker 1:**
>  also say we can apply some self-supervided tasks.
 你可以用不同的数字轮换它，直到90年。

**Speaker 1:**
>  Like, one example is: given an alias,
 好，那我给一个图片，

**Speaker 1:**
>  you can rotate it by different numbers of 90 years.
 我说那个图片不带任何标记，

**Speaker 1:**
>  Okay, so I give an image,
 比如说是0，

**Speaker 1:**
>  I say that image without any tokens,
 然后是90，

**Speaker 1:**
>  which is like 0,
 然后是180，

**Speaker 1:**
>  and then 90,
 然后是270。

**Speaker 1:**
>  and then 180,
 好。

**Speaker 1:**
>  and then 270.

**Speaker 1:**
>  Okay.
 所以你只是——你在用这种轮换，

**Speaker 2:**
>  So
 来生成一个叫"轮换与运算"的任务，

**Speaker 2:**
>  you're just— you're using this rotation
 它有4个不同的类别权重。

**Speaker 2:**
>  to generate a task which is called rotation and operation,
 四个。

**Speaker 2:**
>  which has 4 different class weights.
 好，所以是0、90、180和270。

**Speaker 2:**
>  Four.

**Speaker 1:**
>  Okay, so 0, 90, 180, and 270.
 然后——

**Speaker 2:**
>  And
 而这个其实——你可以考虑一个叫"网络条件"的东西。

**Speaker 2:**
> —

**Speaker 1:**
>  And this actually— you may consider something which is called the network condition.
 比如说，如果模型表现不错，能识别这个例子。

**Speaker 2:**
>  Say like if the model is good, recognizing example.
 那么模型就应该非常相似，能理解——我是说，能理解样本的方向。

**Speaker 1:**
>  Then the model should be

**Speaker 1:**
>  very similar to understand the— I mean, of the direction of the sample.

**Speaker 2:**
>  Right, say like
 对，比如说M，M这样站着的意思是——我是说，比如说这是——这是在这里。

**Speaker 2:**
>  M, M standing l
 对，如果M站在这里，

**Speaker 2:**
> ike this means— I mean, like say this is— this is here.
 它就应该能理解这个在这个方向或这个方向，

**Speaker 1:**
>  Right, if M stands here,
 或者那个方向。

**Speaker 1:**
>  it should be understanding this is at this direction or this direction,
 所以，所以，我是说，理解方向——

**Speaker 1:**
>  or that direction.
 我是说，能够，比如说，理解椅子的方向，

**Speaker 2:**
>  So, so, I mean, understanding the direction—
 对我来说就很好，这样我就能解读这是椅子。

**Speaker 2:**
>  I mean, being able to, like, understanding the direction of the chair
 好，所以这叫"轮换与解读"。

**Speaker 2:**
>  will be good for me to interpret this is the chair.
 好。

**Speaker 1:**
>  Okay, so this is called rotation and interpretation.

**Speaker 2:**
>  Okay.
 呃，但是——但是这里，其实还提到了其他一些任务，对吧？

**Speaker 1:**
>  Uh, but— but her
 比如，呃，像阶段识别、第一阶段校正，

**Speaker 1:**
> e, uh, it's actually mentioned some other, uh, tasks, right?
 第二阶段校正。

**Speaker 1:**
>  Like, uh, like for the phase recognition, phase one correction,
 但这个是用于其他任务的，好吗？

**Speaker 1:**
>  phase two correction.
 呃，我是说，可能是用于阶段识别。

**Speaker 1:**
>  But this is for the other tasks, okay?
 所以你可能——我是说——我是说，这个是用于——

**Speaker 2:**
>  Uh, I mean, probably for the phase identification.
 所以这个是用于阶段识别，不是用于配置。

**Speaker 2:**
>  So you may— I mean, like— I mean, this is for the—
 但按阶段进行分类也——我是说，就是识别。

**Speaker 2:**
>  so this is for the phase recognition, not for the configuration.

**Speaker 2:**
>  But classifying over the phases is also— I mean, recognition.
 抱歉，按阶段识别也是配置的一部分，好吗？

**Speaker 1:**
>  Sorry, recognizing over the phases is also a part of the configuration, okay?
 但对于阶段，它会具体包含地标检测，

**Speaker 1:**
>  But for the phase, it will specifically have the landmark detection
 以及本地校正，呃，不同的任务，好吗？

**Speaker 1:**
>  and the local correction, uh, different tasks, okay?
 但我只是说的是，我是说，更一般一点的东西。

**Speaker 1:**
>  But I'm only talking about, I mean, something more general.
 好。

**Speaker 2:**
>  Okay.
 呃，也就是，呃，比如决策完成，

**Speaker 1:**
>  Uh, which is, uh, like decision completion
 还有，呃，对比学习。

**Speaker 1:**
>  and also, uh, contrastive learning.
 我是说，类似的不同事情。

**Speaker 1:**
>  I mean, different things like that.
 对，所以我们可以有模块，对吧？

**Speaker 2:**
>  Yeah, so we can have the modulus, right?
 所以我们可以有一个不同类型的，

**Speaker 2:**
>  So we can have the one different type
 放在参数之间。

**Speaker 2:**
>  between the parameters.
 而且这个模块也可以应用到

**Speaker 1:**
>  And this modulus can also be applied
 每一层的操作员任务上，

**Speaker 1:**
>  at the operator task at each layer
好的。

**Speaker 1:**
> Okay.
 我们能做的事情很多。

**Speaker 2:**
>  There are many things we can.
 对。

**Speaker 2:**
>  Right.
 比如说，像 50 层那样。

**Speaker 2:**
>  Say, like, a layer of 50.
 我的意思是，你有一个 50 个链接的网络。

**Speaker 2:**
>  I mean, you have a network of 50 links.
 那你把成本用在哪个层级？

**Speaker 2:**
>  Then at which level you apply the cost?
 我的意思是，之后的话，呃，

**Speaker 2:**
>  I mean, at a later, I mean, uh,
 你把它用在哪个层级——

**Speaker 2:**
>  at which level you apply the—
 我的意思是，大概就是，呃，我们的故事。

**Speaker 2:**
>  I mean, kind of, uh, our story.
 我们，对吧，然后你把线性成本用在哪个层级。

**Speaker 2:**
>  Us, right, and at which level you apply the line cost.
 更像是你，呃，或者你去用线性成本。

**Speaker 2:**
>  It's more like you, uh, or you apply the line cost.
 学习成本，呃，把所有层级连同训练因素一起用。

**Speaker 2:**
>  Learning cost, uh, all of the layers along with the training factors.
 好的。

**Speaker 2:**
>  Okay.

**Speaker 2:**
>  So it's actu

**Speaker 2:**
> ally still many
 所以其实还有很多细微的筛选，但带着残余学习，

**Speaker 2:**
>  minute
 一切都会自动化。

**Speaker 2:**
>  curations, but with the residual learning,
 对。

**Speaker 2:**
>  everything is automatic.
 所以其实非常简单。

**Speaker 2:**
>  Right.
 如果是不部署的多个任务，

**Speaker 2:**
>  So it's actually very simple.
 而且没有任何事情发生，我们这个正在发生的任务会被归档。

**Speaker 2:**
>  With non-deployed multiple tasks would be,
 但你只要把它保留为一个任务就行。

**Speaker 2:**
>  and nothing is occurring, we're the occurring task will be filed.
 用来自动化。

**Speaker 2:**
>  But just you leave that as a task.

**Speaker 1:**
>  To automatically.
 调整规模。

**Speaker 2:**
>  Adjust the
 所以，所以这其实就是残余的原因。

**Speaker 2:**
>  scale.
 所以，呃，比如部署和类比。

**Speaker 1:**
>  So, so this is actually why the residual is.

**Speaker 1:**
>  So, uh, like deploy and parable.
 对。对。

**Speaker 2:**
>  Ye
 对。

**Speaker 2:**
> ah. Yeah.
 所以其实还有另一种，呃，方法，比如说，去集成。

**Speaker 1:**
>  Yeah.
 其余部分，因为它可以被读作一个，呃，索引。

**Speaker 1:**
>  So actually there's another, uh, way to, like, integrating.
 对。

**Speaker 1:**
>  The rest because it can be read as one, uh, index.
 所以比如你有好几个残余块，或者——

**Speaker 1:**
>  Right.
 它可以，呃，按顺序进行。

**Speaker 1:**
>  So like you have several residual blocks or.

**Speaker 1:**
>  Can it, uh, in sequence.
 然后最终输出，呃，可以被处理为——

**Speaker 1:**
>  Then the final outputs,

**Speaker 1:**
>  uh, can be treated as.
 算是嵌入式的。

**Speaker 1:**
>  Kind of emb
 对。

**Speaker 1:**
> edded.
 所以你会有，呃，不同的神经网络，

**Speaker 1:**
>  Right.
 不同的后台。

**Speaker 1:**
>  So you are having, uh, different neural networks,
 而且有一些输出是彼此都连接在一起的，

**Speaker 1:**
>  different backstage.
 连在一起。

**Speaker 1:**
>  And there are outputs that are all connected,

**Speaker 1:**
>  together.
 呃，所以你其实是在模拟不同的模型网络，

**Speaker 1:**
>  Uh, so you are actu
 而且它们都——我的意思是，用不同类型的模拟。

**Speaker 1:**
> ally simulating different model networks,
 对。

**Speaker 1:**
>  and they are all— I mean, with different types of simulation.
 然后这些模拟就会——

**Speaker 1:**
>  Right.
 全部合在一起，归到一个类别。

**Speaker 1:**
>  And this simulations are then.
 所以你其实是在提高网络的复杂度，

**Speaker 1:**
>  Are all added together category.
 以确保模型学习不至于变得不重要。

**Speaker 1:**
>  So you are actually increasing the complexity of the network
 对。

**Speaker 1:**
>  to ensure model learning is not important.
 所以我就不再重复，呃，这种被动的说法了。

**Speaker 1:**
>  Yeah.
 更像是那个网格。

**Speaker 1:**
>  So I will not repeat, uh, this like passive.
 但是，呃，就像我刚才提到的：

**Speaker 1:**
>  More like the grid.
 因为你有——因为你在网络里有身份类任务，

**Speaker 1:**
>  But, uh, just like what I mentioned:
 在这个框架里，对吧，

**Speaker 1:**
>  because you have a— because you have the identity tasks
 所以你在添加身份类任务，

**Speaker 1:**
>  in the framework, right,
 以及残余的网络部分。

**Speaker 1:**
>  so you are adding the identity tasks
 然后我们会进行网格检查。

**Speaker 1:**
>  and also the residual network parts.
 网格也可以被集成，

**Speaker 1:**
>  And then we are having a grid inspection.
 到自定义的边缘函数中。

**Speaker 1:**
>  The grid can also be integrated
 好的。

**Speaker 1:**
>  to the customized edge function.
 对。

**Speaker 1:**
>  Okay.
 呃，接下来，我想介绍一下

**Speaker 2:**
>  Yeah.
 另一个不太可能——我是说，重要的操作

**Speaker 1:**
>  Uh, and next, I would like to introduce
 叫做注意力。

**Speaker 1:**
>  another impossible— I mean, important operation
 好的。

**Speaker 1:**
>  which is called attention.
 呃，不过我会说，比如说，

**Speaker 1:**
>  Okay.
 对于我们在这里引入的注意力，

**Speaker 1:**
>  Uh, but, but I would say, like,
过时的关注。

**Speaker 1:**
>  for the attention that we have introduced here,

**Speaker 1:**
> Outdated attention.
 嗯，好，因为通常我们在谈论关注时，

**Speaker 1:**
>  Um, okay, because usually when we're talking about attention,
 基本上就是我们正在精确测量这种相关性，

**Speaker 1:**
>  it basically means that
 在不同特征之间。

**Speaker 1:**
>  we are exactly measuring the correlation
 好，而在最早期的关注中，

**Speaker 1:**
>  between different features.

**Speaker 1:**
>  Okay, and for the very early attention,
 它假设对不同特征的建模

**Speaker 1:**
>  it is
 都嵌入在神经网络之中。

**Speaker 1:**
>  assuming that the modeling of different features
 但在当前阶段，我们所考虑的是

**Speaker 1:**
>  all embedded within the neural network.
 一个更大的模型，用于长时间处理任务，

**Speaker 1:**
>  But at a current stage, what we are considering
 因为这些模型在谅解方面不够稳健。

**Speaker 1:**
>  is a larger model for the long-sentence processing task,
 所以这种关注测量，算是一种陷阱。

**Speaker 1:**
>  in terms of those models are not robust for interpretation enough.
 但关注的主要理念是要相当符合

**Speaker 1:**
>  So this kind of attention measurement is, is kind of a trap.
 某些权重。

**Speaker 1:**
>  But the primary idea for attention is to be quite compliant

**Speaker 1:**
>  with some weights.
 好，所以通过把一些特征地图放进不同的——

**Speaker 1:**
>  Okay, so
 比如给出一张图片，你就有一个特征地图。

**Speaker 1:**
>  by giving some features maps into different—
 可以是 H 乘 W 乘 C 这样。

**Speaker 1:**
> so like given an image, you have a feature map.
 对。

**Speaker 1:**
>  Could be like H times W times C.

**Speaker 2:**
>  Right.
 所以每个类似状态的标记，或者说每个通道，

**Speaker 1:**
>  So each
 都可能以不同方式对最终预测作出贡献。

**Speaker 1:**
>  state-like marker or like each channel
 而且既然它们不应该作出贡献——我是说，从概念上——

**Speaker 1:**
>  they may contribute differently to the final prediction.
 它们可能会以不同方式贡献。

**Speaker 1:**
>  And since they shouldn't contribute—I mean, like, conceptually—
 但在计算层面上，它们都是一样的。

**Speaker 1:**
> they may contribute differently.
 我的意思是，我们把它们当作等同的，对吧？

**Speaker 1:**
>  But as a calculation side, they are all the same.
 但理想情况下，我们应该应用一些缩放，

**Speaker 1:**
>  I mean, we are treating them equivalent, right?
 在每个向量上或每个通道上，

**Speaker 1:**
>  But ideally we should apply some scaling
 用来决定权重。

**Speaker 1:**
>  on each vector or at each channel,
 也就是说，用来自动调整权重，

**Speaker 1:**
>  to like the weight.
 针对特征地图的不同部分。

**Speaker 1:**
>  I mean, to like automatically adjust the weights
 所以这就是我们想要关注的原因。

**Speaker 1:**
>  of different parts of the feature map.
 所以基本上，关注意味着我们在使用

**Speaker 1:**
>  So that's why we want to have attention.
 这些样本来自动执行权重，

**Speaker 1:**
>  So basically attention means that we are using
 这些权重应该应用在每个通道上，

**Speaker 1:**
>  the samples to automatically execute the weights
 或者应用在每个因素上。

**Speaker 1:**
>  that we should apply on each channel
 好。

**Speaker 1:**
>  or on each factor.
 我的意思是，就像我们给出高关注一样，

**Speaker 2:**
>  Okay.
 对我们正在思考的内容，

**Speaker 1:**
>  I mean, just like we are giving high attention
 你要么在给它加权，对吧？

**Speaker 1:**
>  on what we are thinking,
 所以关注和加权其实是相当等同的。

**Speaker 1:**
>  that you are either weighting it, right?
 是。

**Speaker 1:**
>  So attention and weighting are kind of equivalent.
 呃，而在早期阶段，关注只是一个美元符号，

**Speaker 2:**
>  Yes.
 它是有效的。

**Speaker 1:**
>  Uh, and at early stage, attention is just a dollar mark symbol
 是。

**Speaker 1:**
>  that works.
 我的意思是，比如说 feedforward。

**Speaker 2:**
>  Yes.

**Speaker 1:**
>  I mean, like feedforward.
 但后来，我们在考虑一种更广泛化的关注机制，

**Speaker 1:**
>  But later on, we are
 它叫做关注与关注之间的自我关注。

**Speaker 1:**
>  considering a much more generalized attention mechanism,
 而且这通常是在一篇论文中提出的，

**Speaker 1:**
>  which is called self-attention across attention.
 讨论了对变换的实际使用。

**Speaker 1:**
>  And it is normally proposed in a paper
 好。

**Speaker 1:**
>  talking about an actual use of transform.

**Speaker 2:**
>  Okay.

**Speaker 1:**
>  So
 所以我们现在所拥有的关注目前被称为——

**Speaker 1:**
>  the
 我是说，关于那种关注的理念。

**Speaker 1:**
>  attention that we are having now is currently called the—

**Speaker 1:**
> I mean, the thought of that attention.

**Speaker 1:**
> We are having some problems—
我们遇到了一些问题——

**Speaker 2:**
>  So having a problem—
 所以说遇到问题——

**Speaker 2:**
>  I mean, the reason why we just provide it to you guys
 我的意思是，我们之所以直接提供给你们

**Speaker 2:**
>  is we will,
 是因为我们假设想做一些非线性投影

**Speaker 2:**
>  like, suppose we want to do some nonlinear projection
 针对用户特征。

**Speaker 2:**
>  about the user feature.
 比如说，对于一个模型，

**Speaker 2:**
>  Say, like, for a model,
 非线性投影的数值，对吧？

**Speaker 2:**
>  nonlinear projection value, right?
 而对于某些非线性数值，

**Speaker 2:**
>  And for some nonlinear value,
 可能很难用描述来表达

**Speaker 2:**
>  it's probab
 这个非线性数值到底是什么。

**Speaker 2:**
> ly very hard to, like, express by describing
 所以我们就有当前的，

**Speaker 2:**
>  what the nonlinear value is.
 而这只是——

**Speaker 2:**
>  So then we have the current,

**Speaker 2:**
>  and this is just—
 当我们在做一个项目时，把数据

**Speaker 1:**
>  When we
 从初始输入空间到新的对角空间，

**Speaker 1:**
>  are having a, like, project the data
 新空间里的所有点，

**Speaker 1:**
>  from the initial input space to the new diagonal space,
 都需要做最终比较

**Speaker 1:**
>  all the points in the new space,
 或者最终交集模型。对吧？

**Speaker 1:**
>  they all need to do the final comparison
 这就意味着投影矩阵

**Speaker 1:**
>  or the final cross product model. Right?
 在每个样本上应用的那个

**Speaker 1:**
>  And which means that the projection matrix
 会计算它们之间的内积。

**Speaker 1:**
>  that has been applied on each sample
 所以基本上，如果投影矩阵是，比如说，

**Speaker 1:**
>  will do the inner product between them.
 它是 P，

**Speaker 1:**
>  So basically, if the projection matrix is, like,
 那我们就需要计算 P 的 transpose 乘以 P。

**Speaker 1:**
>  it's like P,
 也就是实际的内积。

**Speaker 1:**
>  then we need to calculate P transpose times P.
 对吧？

**Speaker 2:**
>  Which is actual inner product.
 然后在这里，我们在应用一些类似的概念

**Speaker 1:**
>  Right?
 我们想要学习。

**Speaker 1:**
>  And then here, we are applying some similar concepts
 从这里，然后我们想要——

**Speaker 1:**
>  we want to learn.
 我们也想从方法中学习。或者说，

**Speaker 1:**
>  From, and we want to—
 我们想学习我们用来做的映射

**Speaker 1:**
>  we also want to learn from the method. Or, like,
 来进行表示。

**Speaker 1:**
>  we want to learn the mapping that we use
 所以我们会有两个不同的投影矩阵

**Speaker 1:**
>  to represent.
 一个叫 current，

**Speaker 1:**
>  So we will have two different projection matrix
 另一个叫 P。

**Speaker 1:**
>  one is called current,
 所以其实它不是名字的一部分。

**Speaker 1:**
>  another one is called P.
 好，所以我们只是定义——

**Speaker 2:**
>  So actually it's not part of the name.
 为了学习关于 weight matrix，

**Speaker 1:**
>  Okay, so we are just defining—
 它目前是——

**Speaker 2:**
>  To learn about weight matrix,
 我的意思是，就像 current 的 dot Q 一样，

**Speaker 2:**
>  which is currently—
 以及 double P。P。

**Speaker 1:**
>  I mean, just like the dot Q for current,
 然后——然后矩阵的位置

**Speaker 1:**
>  and double P. P.
 在 double Q 和 double K 之间

**Speaker 2:**
>  And then the— then the matrix location
 就是我们所知道的那个。

**Speaker 2:**
>  between the double Q and double K
 好。

**Speaker 2:**
>  is exactly what we know.

**Speaker 1:**
>  Okay.
 而这其实非常简单。

**Speaker 2:**
>  And this is actually a very simple.
 我的意思是，就是——所以对这个数值的内积，

**Speaker 2:**
>  I mean, just— so the inner for the value,
 我们也需要应用这种投影矩阵，

**Speaker 2:**
>  we also need to apply this kind of projection matrix,
 因为我们不确定为什么会有一个原始空间

**Speaker 2:**
>  because we are not sure why there is an original space
 与之相兼容。

**Speaker 2:**
>  is compatible with.
 内部估算的，甚至包括位置上的 double Q 和 double K。

**Speaker 2:**
>  Internal estimated by even location double Q and double K.
 就这样。

**Speaker 1:**
>  And that's it.
 所以我们想从名字里学习。

**Speaker 1:**
>  So we want to learn from the name.
嗯，所以——所以我觉得有一些具体的数学计算。

**Speaker 1:**
> Um, so—so I think there are some concrete mathematical calculations.
 对，没错。

**Speaker 2:**
>  Yeah, right.
 所以，比如说——就算给定输入 x，

**Speaker 2:**
>  So, like, even—like, given the input x,
 我们会用 double Q 和 double K 来把 x 映射到 query 和 P。

**Speaker 2:**
>  we will use double Q and double K to map x to query and P.
 对。

**Speaker 1:**
>  Right.
 然后，嗯，还有矩阵的位置，

**Speaker 2:**
>  And th
 以及缩放。

**Speaker 2:**
> en, um, the matrix location,
 我的意思是，我的意思是，应用一些缩放法，

**Speaker 2:**
>  and then scaling.
 还要应用最优路径。

**Speaker 2:**
>  I mean, I mean, apply some scaler,
 我的意思是，我们也会了解为什么要应用这个路径。

**Speaker 2:**
>  and also apply optimal path.
 好的。

**Speaker 1:**
>  I mean, we also learn why this path is applied.
 然后我们会应用点映射来计算注意力，

**Speaker 2:**
>  Okay.
 因为点映射会把所有权重都归一化。

**Speaker 1:**
>  And then we will apply the dot maps to calculate attention,
 呃，比如说，进到，我的意思是，样本一项项目里。

**Speaker 1:**
>  because dot maps will normalize all of the weights.
 好的。

**Speaker 1:**
>  Uh, into, like, I mean, sample one project.
 然后我们可以用样本一项项的权重

**Speaker 2:**
>  Okay.
 来重新表征输入。

**Speaker 1:**
>  And then we can use the sample one weights

**Speaker 1:**
>  to retabulate the input.
 我的意思是，呃，基本上就是在询问 x 的记录。

**Speaker 2:**
>  I mean, like, uh, I mean,
 好的。

**Speaker 2:**
>  basically asking the record of x.

**Speaker 1:**
>  Okay.
 嗯，所以就是对整个批次所有特征的权重平均值。

**Speaker 2:**
>  Um,
 好的。

**Speaker 2:**
>  so a weighted average of all of the features in the batch.
 呃，我的意思是，比如说，所有的样本在——

**Speaker 1:**
>  Okay.
 我的意思是，抱歉，是特征集中的所有特征。

**Speaker 2:**
>  Uh, I mean, like, all of the samples in the—
 比如说，比如说，给了一个——给了一个图像，

**Speaker 2:**
>  I mean, sorry, all of the features in the feature set.
 呃，抱歉，就是说，给了一个句子。

**Speaker 1:**
>  Say, like, like, given a—given an image,
 所以我觉得这会适用某些东西。

**Speaker 1:**
>  uh, sorry, so like, given a sentence.
 好的。

**Speaker 2:**
>  So I think that applies something.
 所以，比如说，给了一个句子，

**Speaker 1:**
>  Okay.
 那我就有这个对象，对吧？

**Speaker 1:**
>  And so, like, given a sentence,

**Speaker 1:**
>  so I have this object, right?
 所以对每个词，我们都依赖某个嵌入项

**Speaker 1:**
>  So for each
 来表示这个对象。

**Speaker 1:**
>  word, we rely on some embedding
 好的。

**Speaker 1:**
>  to represent this object.
 然后用点乘积方程，

**Speaker 2:**
>  Okay.

**Speaker 1:**
>  And then with the dot product equation,
 我们会用到所有的词。

**Speaker 1:**
>  we are using

**Speaker 1:**
>  all of the words.
 来表示这些问题。

**Speaker 2:**
>  To represent the is
 我的意思是，把这三个都权重平均。

**Speaker 2:**
> sues.
 好的。

**Speaker 1:**
>  I mean, the weighted average of all three of them.

**Speaker 2:**
>  Okay.
 然后，然后。

**Speaker 2:**
>  And
 每个权重平均的权重。

**Speaker 2:**
> , and.

**Speaker 2:**
>  The weights for each weighted average.
 这叫注意力，因为它是从 0 到——

**Speaker 1:**
>  Is called
 在这种情况下，这个词在贡献多大

**Speaker 1:**
>  attention, because it's 0 to—
 对对象的重复。

**Speaker 1:**
>  In this case, how large this word is contributing
 好的。

**Speaker 1:**
>  to the repetition of the object.
 所以这叫注意力。

**Speaker 2:**
>  Okay.
 对结果而言。

**Speaker 1:**
>  So this is called attention.
 我的意思是，对于点乘积，

**Speaker 2:**
>  For the result.
 因为我想我们这里有一个特定的矩阵。

**Speaker 1:**
>  I mean, for the dot product,
 好的。

**Speaker 1:**
>  because I guess we have a specific matrix here.
 但对于前面的注意力，

**Speaker 2:**
>  Okay.
 我们有一个点。

**Speaker 1:**
>  But for the earlier attention,
 我们只是用一个简单的线性图层

**Speaker 1:**
>  we have a dot.
 或者某种可靠的词组网络。

**Speaker 2:**
>  We just use a simple linear layer
 呃，这些——假设它们已经完美地估算了权重

**Speaker 2:**
>  or some faithful word network.
 这些权重可以应用到每个特征上

**Speaker 1:**
>  Uh, that are—that assume that have perfectly estimated the weight
 或者应用到每个通道上。

**Speaker 1:**
>  that can be applied on each feature
 但这太难了，

**Speaker 1:**
>  or on each channel.
其实，这并不完美，对吧？

**Speaker 2:**
>  But this is so hard,
 所以你就会有这种曲线，

**Speaker 1:**
> Actually, it's not perfect, right?
 我是说，算是实际的设计，

**Speaker 1:**
>  So you just have this kind of curve,
 然后你就假设它可能会混在一起，你懂的。

**Speaker 1:**
>  I mean, kind of actual design,
 但事实上，它到底是不是真的，

**Speaker 1:**
>  and you just assume it can mix up, you know.
 那我们来看看。对吧？

**Speaker 1:**
>  But in fact, whether it is really real or not,
 呃，对于软件演示，

**Speaker 1:**
>  so let's see. Right?
 你有清晰的优先相关性计算，

**Speaker 1:**
>  Uh, for the software demonstration,
 用来明确估算交叉验证。

**Speaker 1:**
>  you have clear priorized correlation calculations
 所以这更偏向于，嗯，外部的，

**Speaker 1:**
>  to explicitly estimate cross-validation.
 当然最终输出会更像是，

**Speaker 1:**
>  So this is much more, um, external,
 你懂的，更容易读。好。

**Speaker 1:**
>  and of course the final output will be more like,
 嗯，所以，是的，这里也许我们可以——

**Speaker 1:**
>  you know, readable. Okay.
 所以在，呃，我们可能没有完全准确的例子，

**Speaker 1:**
>  Um, so yeah, so here maybe we can—
 用来说明这个修正是什么，

**Speaker 1:**
>  so in, uh, we may not have the exact example
 但你可以直接用我们得到的索引。

**Speaker 1:**
>  of sentence to indicate what the correction is,
 所以一个简单的运算，会先把图像分割，

**Speaker 1:**
>  but you can just use the index that we get.
 分成几个不同的包。

**Speaker 1:**
>  So a simple operation that will first split the image
 好。

**Speaker 1:**
>  into several different packs.

**Speaker 1:**
>  Okay.
 而且每个包，每个包都可以用

**Speaker 1:**
>  And
 一个嵌入来表示，好吗？

**Speaker 1:**
>  each pack, each pack could be represented
 然后我们想要估算相关性，

**Speaker 1:**
>  by one embedding, okay?
 针对每个包。

**Speaker 1:**
>  And then we want to estimate the correlation
 所以基本上你会用所有的包，

**Speaker 1:**
>  of each package.
 来重新表示每个包。

**Speaker 1:**
>  So basically you use all of the packages
 因为当我们把整个图像分割，

**Speaker 1:**
>  to re-represent each package.
 成不同的包，然后再提取它，

**Speaker 1:**
>  Because when we split the whole image
 为每个包做嵌入时，

**Speaker 1:**
>  into separate packages and then extract it
 我们只是对每个包单独提取嵌入。

**Speaker 1:**
>  embedding for each package,
 而且它没有整个图像的上下文。

**Speaker 1:**
>  we just extract embedding for each package individually.
 对吧？比如说，右上角是 1。好吗？

**Speaker 1:**
>  And it has no context of the whole image.
 所以，比如说，对于上面那个，

**Speaker 1:**
>  Right? So say, like, for the top right, 1. Okay?
 它就只是——有空气。

**Speaker 1:**
>  So, like, for the upper one,
 而且没有空气。

**Speaker 1:**
>  it's just the— have the air.
 然后对于下面那个，好，

**Speaker 1:**
>  And there's no air.
 但有上下文的话，我们就知道，好，

**Speaker 1:**
>  Then for the bottom one, okay,
 它是某种背景空气，

**Speaker 1:**
>  but with context, we know, okay,
 呃，当我们在看图像的时候。

**Speaker 1:**
>  it is some background air,
 特定的地面建筑。

**Speaker 1:**
>  uh, when we are looking at the picture.
 好。

**Speaker 1:**
>  Specific ground building.
 而且我们知道空气只是背景，

**Speaker 1:**
>  Okay.
 所以不应该再提取额外内容。

**Speaker 1:**
>  And we know the air is just background,
 我们应该专注于建筑本身。

**Speaker 1:**
>  and we should not extract additional content.

**Speaker 1:**
>  We should focus on the building itself.
 另外，当我们把所有的包都用来

**Speaker 1:**
>  And also, when we
 重新表示每个包时，

**Speaker 1:**
>  are using all of the packages
 就应该很直观地说，比如，

**Speaker 1:**
>  to re-represent each package,

**Speaker 1:**
>  it should be very intuitive to say, like,
 把数值纠正后的量可能是这个 1、2、3、4、5、6、7、8——

**Speaker 1:**
>  having the
 抱歉，你想要什么？

**Speaker 1:**
>  corrected amount will maybe this 1, 2, 3, 4, 5, 6, 7, 8—
 5、6。嗯？

**Speaker 1:**
>  I'm sorry, what did you want?
 1、2、3、4、5、6。

**Speaker 1:**
>  5, 6. Huh?
 哦，对。

**Speaker 2:**
>  1, 2, 3, 4, 5, 6.
 所以，比如说，这 7 个嵌入具有更高的相关性，

**Speaker 1:**
>  Oh, yeah.
 相对于背景来说，比它们之间的相关性更高。

**Speaker 1:**
>  So, like, this 7 embeddings have much higher correlation
 相比之间的嵌入——

**Speaker 1:**
>  with the background than each other.
 因为它们只是背景，对吧？

**Speaker 1:**
>  Compared to the embeddings amongst—
 我们彼此不理解。

**Speaker 1:**
>  because they're just background, right?
 嗯，好吗？

**Speaker 1:**
>  We do not understand each other.
 所以我们可以——但是这种相似性是怎么——

**Speaker 1:**
>  Um, okay?

**Speaker 1:**
>  So we can— so but how does kind of similarities
它并不能识别你认识的人。

**Speaker 1:**
> It doesn't identify who you know.
 呃，招聘也不能识别特征。

**Speaker 1:**
>  Uh, hiring doesn't identify features.
 招聘有不同的价值观。

**Speaker 1:**
>  Different values hiring.
 好的。

**Speaker 1:**
>  Okay.
 嗯，当然。

**Speaker 2:**
>  Well, of course.
 比较。我是说，比较就是转化。

**Speaker 1:**
>  Compare. I mean, comparing is transforming.
 也就是应用自注意力计算。

**Speaker 1:**
>  Which is applying the self attention calculation.
 我是说，这是自产的注意力测量。

**Speaker 1:**
>  I mean, it's self-product attention measurement.
 结论是——有一点。

**Speaker 1:**
>  With the conclusion of the— There is one thing.
 注意力在这方面不太好。

**Speaker 1:**
>  That attention is not good at.

**Speaker 1:**
>  And
 而注意力不擅长的这一点是。

**Speaker 1:**
>  this thing that attent
 局部自尊。

**Speaker 1:**
> ion is not good at is.
 因为对于网络的结论来说，

**Speaker 1:**
>  The local pride.

**Speaker 1:**
>  Because for the conclusion of the network,
 我们知道我们只会计算关于那个区域的计算，

**Speaker 1:**
>  we know that
 也就是由终端覆盖的区域，

**Speaker 1:**
>  we'll only do the calculation about the area
 然后我们就把结果给终端。

**Speaker 1:**
>  that are covered by the terminal,
 以便对每个运算都做到。

**Speaker 1:**
>  and then we just supply the terminal.
 每个计算，对吧？

**Speaker 1:**
>  To have each operation.
 但基本上，对于结论来说，

**Speaker 2:**
>  Each calculation, right?
 当时有神经网络。

**Speaker 1:**
>  But so basically, for the conclusion,
 我们会采用非常大的输入量。

**Speaker 1:**
>  there were neural networks.
 我们的校正建模在彼此接近的区域之间，

**Speaker 1:**
>  We will do very high input size.
 彼此之间。

**Speaker 1:**
>  Our correction modeling between patches that are close,
 特殊。

**Speaker 1:**
>  to each other.

**Speaker 1:**
>  Special.
 但在这里，我们就忽略这种局部自尊。

**Speaker 1:**
>  But
 所以在建模局部自尊时，

**Speaker 1:**
>  here, we just ignore this kind of local pride.
 呃，抱歉，在建模那些区域时，

**Speaker 1:**
>  So for the modeling of the local prior,
 也就是彼此接近的区域，

**Speaker 1:**
>  uh, sorry, for the modeling of the patches
 转换器在结论方面就没那么好。

**Speaker 1:**
>  that are close to each other,
 不过，另一方面，

**Speaker 1:**
>  transformer is not as good at conclusion.
 转换器可以快速计算相关性，

**Speaker 1:**
>  However, on the other hand,
 也就是事件的相关性。

**Speaker 1:**
>  transformer can rapidly calculate the correlation
 而这种东西，比如顶端转换器，

**Speaker 1:**
>  of the event.
 以及底端转换器。

**Speaker 1:**
>  And this thing like the top transformer
 它们实际上是同一个单位。

**Speaker 1:**
>  and the bottom transformer.
 对吧？

**Speaker 1:**
>  They are actually on the same unit.
 但对于网络的结论来说，它们做不到。

**Speaker 2:**
>  Right?
 它们只能建模插入，

**Speaker 1:**
>  But for the conclusion of the network, they cannot.
 并对其进行变化。

**Speaker 1:**
>  They can only model interpolation
 所以这其实是一个优势，

**Speaker 1:**
>  and vary it.
 转换器擅长的。

**Speaker 1:**
>  So this actually is an advantage
 但我们仍然想应用一些东西，

**Speaker 1:**
>  that the transformer is good at.
 在这里应用一些东西。

**Speaker 1:**
>  But we still want to apply something,
 要学会做一个测量建模，

**Speaker 1:**
>  apply something here.
 针对那些区域或接近的区域，

**Speaker 1:**
>  To have learned to have a measure modeling
 相对于彼此之间。

**Speaker 1:**
>  of the patches or that are close,
 那我们怎么做呢？

**Speaker 1:**
>  with respect to each other.
 我们会应用。

**Speaker 1:**
>  So how we do that?

**Speaker 2:**
>  We will apply.
 编码中的位置的学术特征。

**Speaker 1:**
>  Academic
 编码中的位置意味着，给定了那个、那个，

**Speaker 1:**
>  features of the position in coding.

**Speaker 1:**
>  Position in coding means that given the, the,
 我是说，比如沿高度的索引，

**Speaker 1:**
>  I mean, like the index along the height
 以及宽度的维度，

**Speaker 1:**
>  and the width dimension,
 我们可以使用连续且平滑的函数，

**Speaker 1:**
>  we can use a continuous and smooth function
 来推导最终值。

**Speaker 1:**
>  to derive the final value.
 而这个值是在绘制一比一的测量。

**Speaker 1:**
>  And this value is drawing the one-to-one measurement.
 所以如果位置值是这个值，

**Speaker 1:**
>  So if the position value has this value,
 就意味着如果这个区域对应这个值，

**Speaker 1:**
>  it means that if this patch corresponds to this value,
 我们就会，我们就会精确地。

**Speaker 1:**
>  we will, we will exactly.
 特定位置。

**Speaker 1:**
>  Specific location.
我的意思是，这很多钱。

**Speaker 1:**
> I mean, it's a lot of money.
 对。

**Speaker 2:**
>  Right.
 好。

**Speaker 1:**
>  Okay.
 所以，我们想用这个分区

**Speaker 2:**
>  So, then we want to use this partition
 来指示路径和分区。

**Speaker 2:**
>  inputting to indicate the route and partition.
 针对每一条轨道。

**Speaker 1:**
>  With respect to each track.
 当变频器开始运行时。

**Speaker 2:**
>  When the transformer is starting.
 好，但当然。

**Speaker 1:**
>  Okay, but of course.
 当分区在加载时是否真的在工作，

**Speaker 2:**
>  While the
 没人知道。

**Speaker 2:**
>  partition is loading is really working or not,
 我们只是设计它。

**Speaker 2:**
>  no one knows.
 在某个时候。

**Speaker 1:**
>  We just design it.
 好。

**Speaker 2:**
>  At some time.
 有时候。

**Speaker 1:**
>  Okay.
 我不能说。

**Speaker 2:**
>  Sometimes.
 添加或移除位置。

**Speaker 2:**
>  I can't say.

**Speaker 1:**
>  Adding or removing the position.
 包括。

**Speaker 2:**
>  In
 没有区别。

**Speaker 2:**
> cluding.
 所以。

**Speaker 1:**
>  Makes no difference.

**Speaker 2:**
>  So.
 所以这个嘛，你知道。

**Speaker 1:**
>  So
 算是我研究的一部分。

**Speaker 1:**
>  this is, you know.
 可能是两边都是。

**Speaker 2:**
>  Like part of my study.
 嗯，它不只是有用。

**Speaker 2:**
>  It's probably both parties.
 有时候。

**Speaker 1:**
>  Well, it's not only useful.
 或者在我们生活中总体上。

**Speaker 2:**
>  Sometimes.
 添加或移除。包括。

**Speaker 1:**
>  Or at all in our life.
 呃，只是用非常有限的路径量。

**Speaker 2:**
>  Adding or removing. Including.
 好。

**Speaker 1:**
>  Uh, only to use very limited amount of routine.
 所以。

**Speaker 2:**
>  Okay.
 在这里你可以看到，对于那个，呃，深神经网络。

**Speaker 1:**
>  So.
 你知道，一切都只是概念性的，或者说表演性的。

**Speaker 2:**
>  Here you can see that for the, uh, deep neural network.
 所以在某些表演性的情况下。

**Speaker 1:**
>  You know, everything is just like conceptual or like performative.

**Speaker 2:**
>  So with some performative.
 它有点不工作。

**Speaker 1:**
>  It's kind of
 呃，有些工具可能不行。

**Speaker 1:**
>  do not work.
 但在......

**Speaker 2:**
>  Uh, some tools might not.

**Speaker 1:**
>  But in.
 很多组件。

**Speaker 2:**
>  A lot of
 它不会。

**Speaker 2:**
>  components.
 一些新组件。

**Speaker 2:**
>  It will not.
 对。

**Speaker 1:**
>  Some new components.
 所以。

**Speaker 2:**
>  Right.

**Speaker 1:**
>  So.
 所以这里会有一些指标。

**Speaker 2:**
>  So this is go

**Speaker 2:**
> ing. Some metrics.
 一些，比如为什么这个差距总是被不同的因素挑战。

**Speaker 1:**
>  Some or
 在那之前还没有确认。

**Speaker 1:**
>  like why the gap is always like challenged by different.
 对。

**Speaker 2:**
>  Before that it's not confirmed.
 嗯。

**Speaker 1:**
>  Right.
 嗯。

**Speaker 2:**
>  Yeah.

**Speaker 1:**
>  Yeah.

**Speaker 2:**
>  So
 所以，当我们有这个，呃，深神经网络时。

**Speaker 2:**
>  while we have this, uh, deep neural network.
 不管它是神经网络还是变频器。

**Speaker 1:**
>  Regardless whether it's neuron network or transformer.
 对。

**Speaker 2:**
>  Right.
 它们都起到对特征本身形成的"同意"机制作用。

**Speaker 1:**
>  They all serve
 或者通常我们会看到这个，呃，比如说。

**Speaker 1:**
>  as a consent formation of the feature itself.

**Speaker 2:**
>  Or typically we, we see this, uh, like.
 回退。

**Speaker 1:**
>  Ret
 图像编码器。

**Speaker 1:**
> reat.
 编码器。

**Speaker 2:**
>  Image encoder.
 意思是我们正在编码。

**Speaker 1:**
>  Encoder.

**Speaker 2:**
>  Means that we are encoding.
 把图像中的路径源编码成某一种特定类型的特征。

**Speaker 1:**
>  The rout
 而这个指令流程由图像编码器来绘制。

**Speaker 1:**
> ing source in the image into a specific type of feature.
 对。

**Speaker 1:**
>  And this instruction process is drawn by the image encoder.
 呃，所以再说一次，我已经......

**Speaker 2:**
>  Right.
 阶段。

**Speaker 1:**
>  Uh, so again, I've already.
 当我们谈到那类差距时，我们可以把它们分类。

**Speaker 2:**
>  Stage.
 好。

**Speaker 1:**
>  When we talk about those kind of gaps, we can classify them.
 所以，呃，比如说，给定功率时，我们会有一个很高的......

**Speaker 2:**
>  All right.
 功率风险。

**Speaker 2:**
>  So, um, like, like given power, we have a high.
 它们有点......

**Speaker 1:**
>  Risk of power.
 它们，它们很乱。

**Speaker 2:**
>  They are kind of.
 呃，抱歉。

**Speaker 2:**
>  They are, they are messy.
 它们是功率的特征。

**Speaker 1:**
>  Uh, sorry.
 但这些特征是如何相互依赖的。

**Speaker 1:**
>  They are features of power.
 它们主要是......

**Speaker 2:**
>  But how those features are dependent.
 好。

**Speaker 2:**
>  They are mainly.
 但是哪一个在运行。

**Speaker 1:**
>  Okay.
 我们想使用预训练。

**Speaker 2:**
>  But which is running.
 呃，神经网络。

**Speaker 1:**
>  We want to use the pre-train.
 或者变频器。

**Speaker 2:**
>  Uh, neural network.
 用来提供。

**Speaker 1:**
>  Or transformer.

**Speaker 2:**
>  To serve.
这就形成了一个回收图表。

**Speaker 1:**
>  As an on

**Speaker 1:**
> That makes a chart of retrieve.
 而这些特征带来了，呃，非常丰富的语义差异。

**Speaker 1:**
>  And those features are
 也许我们可以直接应用一些支持向量机器，

**Speaker 1:**
>  committing, uh, very rich semantic difference.
 来处理这些特征。

**Speaker 1:**
>  And maybe we can just apply some support vector machines
 我们现在就能取得相当不错的性能，

**Speaker 1:**
>  on those features.
 用于执行翻译任务。

**Speaker 1:**
>  We can already achieve pretty good performance
 对。

**Speaker 1:**
>  for the performing translation tasks.

**Speaker 2:**
>  Yeah.
 呃，不过当然，呃，要怎么训练它们呢？

**Speaker 1:**
>  Uh,
 好，那要怎么训练这样一个深度的神经网络？

**Speaker 1:**
>  but of course, uh, how to train those?
 我是说，呃，我是说，要怎么训练这些特征，

**Speaker 1:**
>  Okay, how to train such a deep neural network?
 在这种结构里？

**Speaker 1:**
>  I mean, uh, I mean, how to train the features
 比如说，你有互联网，对吧？

**Speaker 1:**
>  in this structure?
 你有那 1,000 多张表。

**Speaker 1:**
>  So, say, like, you have the internet, right?
 你可以直接训练一个非常深度的模型。

**Speaker 1:**
>  You have those 1,000 plus tables.

**Speaker 2:**
>  You can just train a very deep model.
 在互联网上训练，确保模型表现良好。

**Speaker 1:**
>  On the internet
 然后对于这种相当深度的网络，我是说，

**Speaker 1:**
>  and ensure the model is achieving good performance.
 我可以把它纳入考虑。

**Speaker 1:**
>  And then for the pretty deep network, I mean,
 对。

**Speaker 1:**
>  I can take that into.
 对。

**Speaker 2:**
>  Yeah.
 所以你能看到吗？

**Speaker 1:**
>  Yeah.
 呃。

**Speaker 1:**
>  So you can see?
 对于这个深度神经网络，好，

**Speaker 2:**
>  Uh.
 它包含 34 层的所有内容，

**Speaker 1:**
>  For this deep neural network, okay,
 这些都只是简单地被表示出来。

**Speaker 1:**
>  it has 34 layers of all the things
 所以它有相当深度的混沌网络，好，

**Speaker 1:**
>  that are simply represented.
 然后在最末端，它有平均的负载，

**Speaker 1:**
>  So it has pretty deep convolutional networks, okay,
 好，这个平均负载，

**Speaker 1:**
>  and then at the very end it has the average loading
 然后它会通过进行平均负载计算，

**Speaker 1:**
>  okay this average loading
 每一张图像，呃，我是说每一张比特图像，就像，呃，

**Speaker 1:**
>  and then it is and by doing the average loading
 被改成了一个，我是说，一个单一动态的，可能像是

**Speaker 1:**
>  each image is uh I mean each bitmap is like uh
 只是个 1024，好，这个动态向量，

**Speaker 1:**
>  changed to a I mean to a single dynamic maybe like
 而这个向量是......

**Speaker 1:**
>  just a 1024 okay this dynamic vector
 把它变成一张简单、完全精确的线性图像，

**Speaker 1:**
>  and this vector is.
 用于识别。

**Speaker 1:**
>  Have into the one simple fully exactly linear image
 我是说，生成一种逻辑化和规范化的格式，

**Speaker 1:**
>  for the recognition.
 用于识别。

**Speaker 1:**
>  I mean generating a logist and normalized formatting
 对。

**Speaker 1:**
>  for the recognition.
 所以用这种方式，怎么做，我是说，

**Speaker 1:**
>  Right.
 特征结构可以是什么样，

**Speaker 1:**
>  So in that way how to I mean
 我们就把它去掉，好，把这最后的完全精确图层去掉，

**Speaker 1:**
>  what's the feature structure could be

**Speaker 1:**
>  we just remove okay remove this final fully exact layer
 然后我们直接使用那个正在向上走的特征，

**Speaker 1:**
>  and we directly use the feature that is heading up
 作为图像的特征，达到平均值。

**Speaker 1:**
>  to the average fully as a feature of the image.
 好。

**Speaker 1:**
>  Okay.

**Speaker 2:**
>  And all of the
 而所有的侧向驱动都会在这个完全精确图层下全球学习，

**Speaker 2:**
>  lateral drivers
 当整个网络被训练之后。

**Speaker 2:**
>  they are learned globally with this fully exact layer
 在互联网上。

**Speaker 2:**
>  when the whole network gets trained.
 好。

**Speaker 1:**
>  On the internet.
 对。

**Speaker 1:**
>  Okay.

**Speaker 2:**
>  Yeah.
 比如说你有五个，呃，比如说有一个模型，

**Speaker 1:**
>  Say like you have five uh say like there has a model
 它在互联网上被训练，然后你可以模型化五个，呃，

**Speaker 1:**
>  that is trained on the internet and then you may model five uh
 我是说，用于学习任务的设计，基于一些新的数据，

**Speaker 1:**
>  I mean designs on learning tasks on some new data
 这些数据从未被实现过。

**Speaker 1:**
>  that has never been implemented.
 然后你就可以说，用互联网训练的模型，

**Speaker 1:**
>  Then you can just say use the internet training model
 来提取训练过的图像特征，

**Speaker 1:**
>  to extract the trained image features

> 是否具有一个神经

> 网络的一个分支

> ，哦，类似像这样的一个

> 类似的
所以，所以这种操作，呃，

>  rhythm 的一个 forms，OK。
 它叫做，这个——

**Speaker 1:**
>  So, so this kind of operation, uh,
 还有一件我想提到的事情

**Speaker 1:**
>  which is called, which—
 是在讲座里：这一组单元处理模拟

**Speaker 1:**
>  And one other thing that I want to mention
 用于某个新任务，是一个常见的——

**Speaker 1:**
>  in the lecture is that this set of unit treatment imitation
 我是说，它是转移学习的一个具体例子，

**Speaker 1:**
>  for some new task, is a common—
 所谓转移学习，就是我们在转移

**Speaker 1:**
>  I mean, it's a specific example for transfer learning,
 我们学到的知识，来自某个特定数据集，

**Speaker 1:**
>  transfer learning means that we are transferring
 到一个新的数据集中。

**Speaker 1:**
>  the knowledge that we have learned of a specific data set,
 或者从某个特定任务中，

**Speaker 1:**
>  to a new dataset.
 到一个新的任务。

**Speaker 1:**
>  Or from a specific task,
 那么该如何考虑任务呢？

**Speaker 1:**
>  to a new task.
 任务：你可以考虑图像识别，

**Speaker 1:**
>  So how to consider tasks?
 还有——还有对象检测，

**Speaker 1:**
>  Tasks: you can consider image recognition,
 因为在图像识别中，你总是会假设

**Speaker 1:**
>  and also— and also the object detection,
 传感器有一个单一的对象

**Speaker 1:**
>  for the image recognition you are always assuming
 作为图像，而且只有一个对象，

**Speaker 1:**
>  that there is a single object of the sensor
 好，所以你需要识别它。

**Speaker 1:**
>  as the image, and there is only one object,
 而在对象检测方面，

**Speaker 1:**
>  okay, so you need to recognize it.
 图像里会有多个不同的对象，

**Speaker 1:**
>  And for the object detection,
 你需要构建并识别这些对象

**Speaker 1:**
>  there will be multiple different objects in the image,
 并且还要确定这些对象的位置。

**Speaker 1:**
>  and you need to build recognize the object
 所以这里有两个不同的任务。

**Speaker 1:**
>  and also determine the location of the objects.
 那它们有什么不同之处呢？

**Speaker 1:**
>  So there are two different tasks.
 比如说，你有一个图像资产，

**Speaker 1:**
>  And what are different differences?
 可能你有100个资产，

**Speaker 1:**
>  So, say, like you have an image asset,
 然后你有100个数据集；

**Speaker 1:**
>  maybe you have 100 assets,
 同样在转写任务中，

**Speaker 1:**
>  then you have 100 data sets;
 比如只做一个人脸识别，

**Speaker 1:**
>  also for the transcript task,
 对，用来识别不同的脸。

**Speaker 1:**
>  like maybe just a face recognition,
 所以这叫做——

**Speaker 1:**
>  yeah, to recognize a different faces.
 所以你实际上是在转移——

**Speaker 1:**
>  So this is called—
 你在使用预训练的模型

**Speaker 1:**
>  so you are actually transferring—
 在图像资产上，然后这里有一个任务。

**Speaker 1:**
>  you are using the model pre-trained
 所以一个新的数据集，比如人脸识别，

**Speaker 1:**
>  on the image asset, and there is a task.
 会去做一个新任务，比如对象检测。

**Speaker 1:**
>  So a new data set, like face recognition,
 而这种知识传递——

**Speaker 1:**
>  work to a new task, like object detection.
 我是说，因为那些预训练的图像模型，

**Speaker 1:**
>  And this kind of knowledge transferring—
 它们不应该像新的数据集那样好用

**Speaker 1:**
>  I mean, because those image pre-trained images model,
 或者像新的任务那样好用，对吧？

**Speaker 1:**
>  they are not supposed to be good as the new data set
 但它们仍然是被共享的某些知识

**Speaker 1:**
>  or the new task, right?
 并用于某些任务中的某些事情。

**Speaker 1:**
>  But they are still some knowledge that are shared
 好，所以这就是关于转移学习。

**Speaker 1:**
>  and used for some things on one task.
 对。

**Speaker 1:**
>  Okay, so this is about transfer learning.
 但转移学习——其实是一个非常，呃，

**Speaker 1:**
>  Yeah.
 很概念性的概念，而这里我们有一些例子

**Speaker 1:**
>  But transfer learning is— is really a very, uh,
 比如说，你有各种各样的，像是，

**Speaker 1:**
>  general concept, and here we have some examples
 我是说，你在使用，或者你并没有在使用

**Speaker 1:**
>  of, say, like you have all, like,
 预训练的图像特性。

**Speaker 1:**
>  I mean, you use, or like you are not using
 然后你实际上会得到不同的形式，对吧？

**Speaker 1:**
>  the pre-trained image features.
 而且通常我们看到，使用图像识别

**Speaker 1:**
>  And then you are actually getting different forms, right?
 作为——作为特性，呃，

**Speaker 1:**
>  And usually we saw that using the image recognition
 作为特性特征，会给你一些更好的，

**Speaker 1:**
>  as the— as the features, uh,
 呃，形式。

**Speaker 1:**
>  as the feature character will give you some better,
 呃，对，所以我觉得，呃，呃，对，

**Speaker 1:**
>  uh, forms.
 所以我想就这些了。

**Speaker 1:**
>  Uh, yeah, so I think, uh, uh, yeah,
 举个快速的例子，然后我们切换一下。

**Speaker 1:**
>  so I think that's about it.

**Speaker 2:**
>  Quick example, and then we switch it.