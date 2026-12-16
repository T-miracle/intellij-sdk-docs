<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 插件签名

<link-summary>Plugin signing ensures that end users install an unmodified plugin distribution.</link-summary>

插件签名是在2021.2版本发布周期中引入的一种机制，旨在提高[JetBrains Marketplace](https://plugins.jetbrains.com)以及我们所有基于IntelliJ的IDE的安全性。

市场签名的设计目的是确保插件在发布和交付流程中不被修改。
如果作者没有对插件进行签名或者其证书被撤销，安装过程中 IDE 将显示警告对话框。

在我们这一方面，我们将检查密钥的公共部分是否存在，并验证签名。
这类似于[Google上传密钥](https://developer.android.com/studio/publish/app-signing#generate-key)的机制。

## 签名如何运作 {id="how-signing-works"}

为确保文件未被修改，文件将被签名两次 - 首先由插件作者，然后由 JetBrains Marketplace。

<procedure title="Signing and Verification Process">

- 插件作者生成密钥对~~并将公共部分上传到 JetBrains Marketplace~~（此功能尚不可用）。
- 构建工具在组装过程中对插件文件进行签名。
- The user uploads the plugin distribution file to the [JetBrains Marketplace](https://plugins.jetbrains.com).
- JetBrains Marketplace 检查用户配置文件中是否存在公钥。
- JetBrains Marketplace 验证签名。
- JetBrains 签名验证流程如下：
  - JetBrains CA 在此处充当事实来源。
  - 其公共部分将被添加到 IDE Java TrustStore 中，而私有部分将仅被使用一次来生成一个中间证书。
  - JetBrains CA 的私钥是超级保密的；实际上，我们已经说得太多了。

</procedure>

中间证书颁发一个将用于签署插件的证书。
通过这种方式，将有可能重新生成这个证书，而不需要访问 JetBrains CA 的绝密私钥。
中间证书的私钥被颁发并存储在 AWS 证书管理器中，没有任何应用程序可以访问它；人们的访问权限也受到限制。
因此，现在我们有了一个基于 AWS 的中间 CA。
中间证书的公开部分将与签名证书一起添加到插件文件中。

签署插件的证书也被安全地存储。
JetBrains Marketplace 使用 AWS KMS 作为签名提供程序来签署插件文件。

## 签名方式 {id="signing-methods"}

为了提供适合插件签名的方法，我们引入了 [Marketplace ZIP Signer](https://github.com/JetBrains/marketplace-zip-signer) 库。
For Gradle-based projects, it can be used conveniently using the provided tasks via [](#gradle-integration).
此外，也可以使用独立的 [CLI工具](#cli-tool)。

这两种方法都需要已存在私有证书密钥。

### 生成私钥 {id="generate-private-key"}

> 切勿向版本控制系统提交凭据。
> 请使用环境变量，例如：
> ```
> token.set(providers.environmentVariable("PUBLISH_TOKEN"))
> password.set(providers.environmentVariable("PRIVATE_KEY_PASSWORD"))
> ```
>
{style="warning" title="Storing Secrets"}

要生成 RSA <path>private.pem</path> 私钥，请在终端中运行 `openssl genpkey` 命令，如下所示：

```bash
openssl genpkey\
  -aes-256-cbc\
  -algorithm RSA\
  -out private_encrypted.pem\
  -pkeyopt rsa_keygen_bits:4096
```

之后，需要将其转换为 RSA 形式：

```bash
openssl rsa\
  -in private_encrypted.pem\
  -out private.pem
````

At this point, the generated <path>private.pem</path> content should be provided to the
`signPlugin.privateKey` property
([2.x](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-privateKey), [1.x](tools_gradle_intellij_plugin.md#tasks-signplugin-privatekey)).
The provided password should be specified as the `signPlugin.password` property
([2.x](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-password), [1.x](tools_gradle_intellij_plugin.md#tasks-signplugin-password)).

下一步，我们将生成一个 <path>chain.crt</path> 证书链：

```bash
openssl req\
  -key private.pem\
  -new\
  -x509\
  -days 365\
  -out chain.crt
```

The content of the <path>chain.crt</path> file will be used for the `signPlugin.certificateChain` property
([2.x](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-certificateChain), [1.x](tools_gradle_intellij_plugin.md#tasks-signplugin-certificatechain)).

> 当上传公钥到JetBrains Marketplace可用时，将会添加关于基于私钥生成公钥的信息。

### Gradle 集成 {id="gradle-integration"}

#### IntelliJ Platform Gradle Plugin (2.x)

[](tools_intellij_platform_gradle_plugin.md) 提供了 [`signPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin) 任务。
该任务在以下任务开始前自动执行：[`publishPlugin`](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin)，前提是已指定 [`signPlugin.certificateChain`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-certificateChain) 和 [`signPlugin.privateKey`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-privateKey) 属性。
否则，它将被跳过。

参阅 [`intellijPlatform.signing`](tools_intellij_platform_gradle_plugin_extension.md#intellijPlatform-signing) 了解配置详情。

##### 使用文件配置 {id="configuration-using-files"}

除了通过 `signPlugin.certificateChain` 和 `signPlugin.privateKey` 属性直接提供证书链和私钥，还可以指定包含相应内容的文件路径。
使用 [`signPlugin.certificateChainFile`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-certificateChainFile) 和 [`signPlugin.privateKeyFile`](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin-privateKeyFile) 属性。


#### Gradle IntelliJ Plugin (1.x)
{collapsible="true" default-state="collapsed"}

<primary-label ref="Obsolete"/>

[](tools_gradle_intellij_plugin.md) 提供了 [`signPlugin`](tools_gradle_intellij_plugin.md#tasks-signplugin) 任务。
该任务在以下任务开始前自动执行：[`publishPlugin`](tools_gradle_intellij_plugin.md#tasks-publishplugin)，前提是已指定 [`signPlugin.certificateChain`](tools_gradle_intellij_plugin.md#tasks-signplugin-certificatechain) 和 [`signPlugin.privateKey`](tools_gradle_intellij_plugin.md#tasks-signplugin-privatekey) 属性。
否则将跳过签名。

以下是 [`signPlugin`](tools_gradle_intellij_plugin.md#tasks-signplugin) 任务的配置示例：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
signPlugin {
  certificateChain.set("""
    -----BEGIN CERTIFICATE-----
    MIIElgCCAn4CCQDo83LWYj2QSTANBgkqhkiG9w0BAQsFADANMQswCQYDVQQGEwJQ
    ...
    gdZzxCN8t1EmH8kD2Yve6YKGFCRAIIzveEg=
    -----END CERTIFICATE-----
  """.trimIndent())

  privateKey.set("""
    -----BEGIN RSA PRIVATE KEY-----
    MIIJKgIBAAKCAgEAwU8awS22Rw902BmwVDDBMlTREX440BAAVM40NW3E0lJ7YTJG
    ...
    EnNBfIVFhh6khisKqTBWSEo5iS2RYJcuZs961riCn1LARztiaXL4l17oW8t+Qw==
    -----END RSA PRIVATE KEY-----
  """.trimIndent())

  password.set("8awS22%#3(4wVDDBMlTREX")
}

publishPlugin {
  token.set("perm:a961riC....l17oW8t+Qw==")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
signPlugin {
  certificateChain = """
    -----BEGIN CERTIFICATE-----
    MIIElgCCAn4CCQDo83LWYj2QSTANBgkqhkiG9w0BAQsFADANMQswCQYDVQQGEwJQ
    ...
    gdZzxCN8t1EmH8kD2Yve6YKGFCRAIIzveEg=
    -----END CERTIFICATE-----
  """.stripIndent()

  privateKey = """
    -----BEGIN RSA PRIVATE KEY-----
    MIIJKgIBAAKCAgEAwU8awS22Rw902BmwVDDBMlTREX440BAAVM40NW3E0lJ7YTJG
    ...
    EnNBfIVFhh6khisKqTBWSEo5iS2RYJcuZs961riCn1LARztiaXL4l17oW8t+Qw==
    -----END RSA PRIVATE KEY-----
  """.stripIndent()

  password = "8awS22%#3(4wVDDBMlTREX"
}

publishPlugin {
  token = "perm:a961riC....l17oW8t+Qw=="
}
```

</tab>
</tabs>

##### 使用文件 {id="using-files"}

与直接提供密钥和证书链内容的 [`signPlugin.privateKey`](tools_gradle_intellij_plugin.md#tasks-signplugin-privatekey) 和
[`signPlugin.certificateChain`](tools_gradle_intellij_plugin.md#tasks-signplugin-certificatechain) 属性不同，  
也可以指定包含密钥和证书链内容的文件路径。  
为此，请使用 [`signPlugin.privateKeyFile`](tools_gradle_intellij_plugin.md#tasks-signplugin-privatekeyfile) 和
[`signPlugin.certificateChainFile`](tools_gradle_intellij_plugin.md#tasks-signplugin-certificatechainfile) 属性。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
signPlugin {
  certificateChainFile.set(file("certificate/chain.crt"))
  privateKeyFile.set(file("certificate/private.pem"))
  password.set("8awS22%#3(4wVDDBMlTREX")
}

publishPlugin {
  token.set("perm:a961riC....l17oW8t+Qw==")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
signPlugin {
  certificateChainFile = file("certificate/chain.crt")
  privateKeyFile = file("certificate/private.pem")
  password = "8awS22%#3(4wVDDBMlTREX"
}

publishPlugin {
  token = "perm:a961riC....l17oW8t+Qw=="
}
```

</tab>
</tabs>

### 向 IDE 提供密钥 {id="provide-secrets-to-ide"}

本地开发时，建议通过 _Run/Debug Configuration_ 设置环境变量，避免在项目配置中写入固定的密钥值。

要指定 `PUBLISH_TOKEN` 等密钥以及
`signPlugin` Gradle 任务（[2.x](tools_intellij_platform_gradle_plugin_tasks.md#signPlugin), [1.x](tools_gradle_intellij_plugin.md#tasks-signplugin)）所需的值，请按如下方式修改 Gradle 配置：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
signPlugin {
  certificateChain.set(providers.environmentVariable("CERTIFICATE_CHAIN"))
  privateKey.set(providers.environmentVariable("PRIVATE_KEY"))
  password.set(providers.environmentVariable("PRIVATE_KEY_PASSWORD"))
}

publishPlugin {
  token.set(providers.environmentVariable("PUBLISH_TOKEN"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
signPlugin {
  certificateChain = providers.environmentVariable("CERTIFICATE_CHAIN")
  privateKey = providers.environmentVariable("PRIVATE_KEY")
  password = providers.environmentVariable("PRIVATE_KEY_PASSWORD")
}

publishPlugin {
  token = providers.environmentVariable("PUBLISH_TOKEN")
}
```

</tab>
</tabs>

In the <control>Run/Debug Configuration</control> for `publishPlugin` Gradle task
([2.x](tools_intellij_platform_gradle_plugin_tasks.md#publishPlugin), [1.x](tools_gradle_intellij_plugin.md#tasks-publishplugin)),
provide <control>Environment Variables</control> using relevant environment variable names:

![运行/调试 配置环境变量](plugin_singing_env_variables.png)

> 注意，私钥和证书链都是多行值。
> 在提供单行字段到 <control>Environment Variables</control> 面板之前，需要先使用 Base64 编码进行转换。
>
> The corresponding Gradle task properties will automatically detect and decode the Base64-encoded values.
>
{style="warning" title="Encoding Values"}

### CLI 命令行工具 {id=cli-tool}

<tldr id="tldr">

**Current Release**: %marketplace-zip-signer-version%

**GitHub**: [Releases & Changelog](https://github.com/JetBrains/marketplace-zip-signer/releases), [Issue Tracker](https://github.com/JetBrains/marketplace-zip-signer/issues)

**JetBrains Platform Forum**: [Marketplace](https://platform.jetbrains.com/c/marketplace/8) category

</tldr>

CLI tool is required when not using either Gradle plugin – i.e., when working with [Themes](developing_themes.md).

Get the latest Marketplace ZIP Signer CLI Tool version from the GitHub Releases page.
在下载了`<path>marketplace-zip-signer-cli.jar</path>`后，执行如下：

```bash
java -jar marketplace-zip-signer-cli.jar sign\
  -in "unsigned.zip"\
  -out "signed.zip"\
  -cert-file "/path/to/chain.crt"\
  -key-file "/path/to/private.pem"\
  -key-pass "PRIVATE_KEY_PASSWORD"
```

## 签署自定义存储库 {id="signing-for-custom-repositories"}

Signing plugins hosted on a [custom plugin repository](custom_plugin_repository.md) can be achieved for added trust between the repository and installation.
不过，与市场不同，自定义仓库不会使用 JetBrains 密钥重新签署插件。
相反，可以使用受信任的私人 CA（证书颁发机构）或自签名证书来签署和验证插件。

### 验证 {id="verification"}

本节介绍使用非 JetBrains 证书时的验证流程。
从 2021.2 版本开始，IntelliJ 基于的 IDE 在验证时会检查插件是否由 JetBrains CA 证书签署，或者用户通过 <ui-path>Settings（设置） | Plugins（插件） | Manage Plugin Certificates（管理插件证书）</ui-path> 提供的任何公钥签署。
在 2021.2.1 版本中，添加了一个系统属性：`intellij.plugins.truststore`，指向一个受信任的 JKS 信任存储。
在验证过程中，插件的公钥从签名中提取。
将链中的最后一个证书条目与上述存储中的证书进行匹配。

### 使用受信任的内部 CA {id="using-a-trusted-internal-ca"}

如果有内部 CA 可用，您可以使用它来生成用于签署的证书。
在选择这种方法时，证书链在链的末尾包括根 CA 的公钥。

采用这种方法，可能已经存在并可以使用现有的内部 TrustStore。
在选择 TrustStore 时，请确保 CA 受限于您信任的内部 CA。
使用带有公共 CA 的 TrustStore 可能会使用户面临攻击风险。

如果无法将 TrustStore 添加到用户的环境中，用户也可以将根 CA 的公钥添加到 <ui-path>Settings | Plugins | Manage Plugin Certificates</ui-path> 中。

### 使用自签名证书 {id="using-self-signed-certificates"}

如果没有内部 CA，使用自签名证书是一个选择。
要生成密钥和公钥，请参见：[生成私钥](#generate-private-key)。

如果要向用户提供一个 TrustStore，您可以使用 `keytool` 生成一个，使用公钥：

```bash
keytool -import -alias IdeaPlugin -file chain.crt -keystore pluginKeystore.jks -storepass changeit
```

（注意：TrustStore 密码必须保持为 `changeit`）

否则，用户可以手动将公钥添加到 <ui-path>Settings | Plugins | Manage Plugin Certificates</ui-path>。

## 插件签名验证 {id=plugin-signature-verification}

使用 Gradle 的 `verifyPluginSignature` 任务验证插件签名（[2.x](tools_intellij_platform_gradle_plugin_tasks.md#verifyPluginSignature)、[1.x](tools_gradle_intellij_plugin.md#tasks-verifypluginsignature)）。

默认情况下，该任务使用与 `signPlugin` 任务相同的证书链，详见 [](#gradle-integration)。

要使用[CLI 工具](#cli-tool)验证签名，请执行以下 `verify` 命令：

```bash
java -jar marketplace-zip-signer-cli.jar verify\
  -in "signed.zip"\
  -cert "/path/to/chain.crt"
```
