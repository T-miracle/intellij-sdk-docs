<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# EDT 上的协程与锁

<link-summary>解释了“允许通过显式读锁访问”的断言消息，自2025.1版本起该消息可安全忽略。</link-summary>

> 本页面已过时，将来将被移除。
>
> 它包含关于线程模型计划变更以及插件为正确运行所需调整的信息。
>
> 自 2025.1 版本起，该问题已在 IntelliJ 平台内部解决，**插件无需进行任何代码调整**。
>
{title="本页内容已过时" style="warning"}

有时在运行于 [内部模式](enabling_internal.md) 的 IDE 中会观察到类似以下的错误：

```text
Access is allowed with explicit read lock.
Now each coroutine scheduled on EDT wrapped in implicit write intent
lock (which implies read lock too). This implicit lock will be removed
in future releases.
Please, use explicit lock API like ReadAction.run(),
WriteIntentReadAction.run(), readAction() or writeIntentReadAction()
to wrap code which needs lock to access model or PSI.
Please note, that read action API can re-schedule your code
to background threads, if you are sure that your code need
to be executed on EDT, you need to use write intent read action.
```

这并非真正的错误。
一切正常，未发生数据竞争。

该断言消息是为使插件能够适应 IntelliJ 平台变更而设计的，但现在已不再必要。
可安全忽略该信息。
