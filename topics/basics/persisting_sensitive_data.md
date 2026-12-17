<!-- Copyright 2000-2026 JetBrains s.r.o. and contributors. Use of this source code is governed by the Apache 2.0 license. -->

# 敏感数据的持久化

<link-summary>使用 Credentials Store API 安全地存储密码、令牌及其他敏感数据。</link-summary>

凭证存储 API 会安全地存储敏感用户数据，包括密码、API 密钥、私钥和服务器 URL。

使用 [`PasswordSafe`](%gh-ic%/platform/credential-store/src/ide/passwordSafe/PasswordSafe.kt) 来管理凭证。
所需元素包括：

- 以 _服务名称_ 形式表示的凭证的人可读描述，
- _凭证属性_（元数据），包含服务名称以及可选的用户名或其他身份，
- 实际的凭证值，例如密码或 API 密钥，通常以 `String` 形式表示。

这是一个类似服务的类，且为 [服务检索规则适用](plugin_services.md#retrieving-a-service)。

## 带服务名称的凭证可读描述 {id="human-readable-description-of-credentials-with-service-names"}

IntelliJ SDK API 中的 [`generateServiceName()`](%gh-ic%/platform/credential-store/src/credentialStore/CredentialAttributes.kt) 函数可一致地命名凭证，以便在密码管理器中或当用户被要求允许 IDE 访问密钥时能够被轻松识别。
传递一个标识插件或其功能区域的子系统名称，以及一个标识特定密钥的键，例如密码的账户名称或访问令牌的服务器名称。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import com.intellij.credentialStore.generateServiceName

val serviceName =
    generateServiceName("My Service", "john.doe")
```
</tab>
<tab title="Java" group-key="java">

```java
import com.intellij.credentialStore.CredentialAttributesKt;

String serviceName = CredentialAttributesKt
    .generateServiceName("My Service", "john.doe");
```
</tab>
</tabs>

这将生成以下服务名称：

```text
IntelliJ Platform My Service - john.doe
```

例如，此类服务名称会出现在 macOS Keychain Access 应用程序中作为钥匙串条目名称。

## 使用凭证属性将身份附加到凭证上 {id="attaching-identity-to-credentials-with-credentials-attributes"}

一个 [`CredentialAttributes`](%gh-ic%/platform/credential-store/src/credentialStore/CredentialAttributes.kt) 实例封装了凭证元数据。
为了存储用户名、账户名称或其他身份信息，将其与服务名称一起设置。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import com.intellij.credentialStore.generateServiceName

//...

private fun credentialAttributesOf(username: String): CredentialAttributes {
  val serviceName = generateServiceName("My Service", username)
  return CredentialAttributes(serviceName, username)
}
```

</tab>
<tab title="Java" group-key="java">

```java
import com.intellij.credentialStore.CredentialAttributesKt;

// ...

private static CredentialAttributes credentialAttributesOf(String username) {
  String serviceName = CredentialAttributesKt
      .generateServiceName("My Service", username);
  return new CredentialAttributes(serviceName, username);
}
```

</tab>
</tabs>

## 密码管理 {id="password-management"}

### 存储密码 {id="storing-passwords"}

要存储基于 `String` 的密码，请使用 `PasswordSafe` 实例：

1. 生成 [服务名称](#human-readable-description-of-credentials-with-service-names)。
2. 创建 [凭证属性](#attaching-identity-to-credentials-with-credentials-attributes)。
3. 使用 `setPassword()` 方法，结合 [凭证属性](#attaching-identity-to-credentials-with-credentials-attributes) 实例和密码值。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
@Service
class PasswordService {
  suspend fun save(username: String, password: String) {
    withContext(Dispatchers.IO) {
      PasswordSafe.instance
          .setPassword(credentialAttributesOf(username), password)
    }
  }

  private fun credentialAttributesOf(username: String): CredentialAttributes {
    // see above for definition
  }
}
```
</tab>
<tab title="Java" group-key="java">

```java
@Service
public final class PasswordService {
  @RequiresBackgroundThread
  public void save(String username, String password) {
    PasswordSafe.getInstance()
        .setPassword(credentialAttributesOf(username), password);
  }

  private CredentialAttributes credentialAttributesOf(String username) {
    // see above for definition
  }
}
```
</tab>
</tabs>

> `PasswordSafe` 的 `setPassword()` 方法是阻塞的，不得在EDT线程上调用。
> 在Kotlin中，建议声明一个 [轻量级服务](plugin_services.md#light-services)，并使用在I/O调度器上调用 `PasswordSafe` 方法的挂起函数。
{style="warning" title="不要在 EDT 上使用 `PasswordSafe`"}

密码会持久化存储在 [操作系统特定的存储](#storage) 中。

### 获取密码 {id="retrieving-passwords"}

要获取已存储的密码：

1. 生成 [服务名称](#human-readable-description-of-credentials-with-service-names)。
2. 创建 [凭证属性](#attaching-identity-to-credentials-with-credentials-attributes)。
3. 使用 `getPassword()` 方法，结合这些凭证属性来查询密码。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
suspend fun find(username: String): String? = withContext(Dispatchers.IO) {
  PasswordSafe.instance.getPassword(credentialAttributesOf(username))
}
```
</tab>
<tab title="Java" group-key="java">

```java
@RequiresBackgroundThread
public String find(String username) {
  return PasswordSafe.getInstance()
      .getPassword(credentialAttributesOf(username));
}
```
</tab>
</tabs>

> `PasswordSafe` 的 `getPassword()` 方法是阻塞的，不得在EDT线程上调用。
{style="warning" title="不要在 EDT 上使用 `PasswordSafe`"}

> `PasswordSafe` 不提供获取所有已存储凭证的API，
> 也不支持获取所有已存储的用户名或其他身份标识。
> 如果当前用户身份必须持久化，例如已认证用户，请将其单独存储在 [持久化状态组件](persisting_state_of_components.md) 中。
>
{style="note"}

## API 密钥管理 {id="api-key-management"}

API 密钥管理与 [密码管理](#password-management) 总体上类似，但有两个显著区别。

1. 服务名称可以是常量字符串。
2. `CredentialAttributes` 中的 `userName` 属性未设置。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
@Service
class ApiKeyService {
  private val serviceName =
      generateServiceName("My Credentials Storage", "API Key")

  suspend fun save(apiKey: String) = withContext(Dispatchers.IO) {
    PasswordSafe.instance
        .setPassword(CredentialAttributes(serviceName), apiKey)
  }

  suspend fun load(): String? = withContext(Dispatchers.IO) {
    PasswordSafe.instance
        .getPassword(CredentialAttributes(serviceName))
  }
}
```

</tab>

<tab title="Java" group-key="java">

```java
@Service
public final class ApiKeyService {
  private static final String SERVICE_NAME = CredentialAttributesKt
      .generateServiceName("My Credentials Storage", "API Key");

  @RequiresBackgroundThread
  public void save(String apiKey) {
    PasswordSafe.getInstance()
        .setPassword(new CredentialAttributes(SERVICE_NAME), apiKey);
  }

  @RequiresBackgroundThread
  public String load() {
    return PasswordSafe.getInstance()
        .getPassword(new CredentialAttributes(SERVICE_NAME));
  }
}
```

</tab>
</tabs>

> 与线程安全相同的规则适用：两个方法都不能在EDT上被调用。
> 在正确的调度器上运行这些挂起函数可确保正确性。
{style="warning" title="不要在 EDT 上使用 `PasswordSafe`"}

## 私钥及其他非字符串凭证 {id="private-keys-and-other-non-string-credentials"}

当存储无法简单用字符串表示的复杂凭证（如私钥）时，请使用 `PasswordSafe` 的类似映射行为。
使用 `CredentialAttributes` 作为键，而 `Credential` 实例表示值。

使用以下 `PasswordSafe` 方法：

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
operator fun set(attributes: CredentialAttributes, credentials: Credentials?)
operator fun get(attributes: CredentialAttributes): Credentials?
```

两个函数[支持 `[key]` 的简写语法](https://kotlinlang.org/docs/map-operations.html#retrieve-keys-and-values)。
</tab>
<tab title="Java" group-key="java">

```java
public void set(CredentialAttributes attributes, @Nullable Credentials credentials);
public @Nullable Credentials get(CredentialAttributes attributes);
```
</tab>
</tabs>

构造一个 `Credential` 实例，允许从 `String` 实例、字节数组和字符数组中设置用户名和凭证值。

在获取 `Credential` 值时，其凭证由 `OneTimeString` 表示，这是一个封装敏感数据的包装器，可被使用并随后清除。
这样的字符串可以序列化为标准的 `String` 实例、字符数组或字节数组。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
@Service
class PrivateKeyService {

  suspend fun save(identity: String, privateKey: PrivateKey) = withContext(Dispatchers.IO) {
    val credentialAttributes = credentialAttributesOf(identity)
    privateKey.encoded?.let { keyBytes: ByteArray ->
      PasswordSafe.instance[credentialAttributes] = Credentials(identity, keyBytes)
    }
  }

  suspend fun find(identity: String): PrivateKey? = withContext(Dispatchers.IO) {
    val credentialAttributes = credentialAttributesOf(identity)
    val credentials: Credentials? = PasswordSafe.instance[credentialAttributes]
    val keyBytes: ByteArray? = credentials?.password?.toByteArray()
    keyBytes?.let {
      loadPrivateKey(keyBytes)
    }
  }

  private fun credentialAttributesOf(identity: String): CredentialAttributes
    // see password management example

  private fun loadPrivateKey(keyBytes: ByteArray): PrivateKey {
    // implement as necessary
  }
}
```
</tab>
<tab title="Java" group-key="java">

```java
@Service
public final class PrivateKeyService {

  @RequiresBackgroundThread
  public void save(String identity, PrivateKey key) {
    byte[] keyBytes = key.getEncoded();
    if (keyBytes == null) {
      return;
    }

    CredentialAttributes attributes = createCredentialAttributes(identity);
    PasswordSafe.getInstance().set(attributes, new Credentials(identity, keyBytes));
  }

  @RequiresBackgroundThread
  public PrivateKey find(String identity) {
    CredentialAttributes credentialAttributes = createCredentialAttributes(identity);
    Credentials credentials = PasswordSafe.getInstance().get(credentialAttributes);
    if (credentials == null) {
      return null;
    }

    OneTimeString password = credentials.getPassword();
    if (password == null) {
      return null;
    }

    byte[] keyBytes = password.toByteArray();
    if (keyBytes == null) {
      return null;
    }
    return loadPrivateKey(keyBytes);
  }

  private CredentialAttributes credentialAttributesOf(String identity) {
    // see password management example
  }

  private PrivateKey loadPrivateKey(byte[] keyBytes) {
    // implement as necessary
  }
}
```
</tab>
</tabs>

## 移除凭证 {id="removing-credentials"}

为了移除已存储的凭证，请将 `null` 传递给 `credentials` 参数。

<tabs group="languages">
<tab title="Kotlin" group-key="kotlin">

```kotlin
PasswordSafe.instance[credentialAttributesOf(identity)] = null
```
</tab>
<tab title="Java" group-key="java">

```java
PasswordSafe.getInstance().set(credentialAttributesOf(identity), null);
```
</tab>
</tabs>

## 在远程开发上下文中获取凭证 {id="retrieving-credentials-in-remote-development-context"}
<primary-label ref="2025.3"/>

对于 [远程开发](https://www.jetbrains.com/help/idea/remote-development-overview.html)，`PasswordSafe` 在 Kotlin 代码中提供了获取凭证的另一种方式。

```kotlin
suspend fun getAsync(attributes: CredentialAttributes): Ephemeral<Credentials>
```

[//]: # (TODO: add Java example or state that it is possible only in Kotlin)

除了对协程友好外，它还会返回“临时”凭证，这些凭证仅在客户端连接到后端的 [远程开发](https://www.jetbrains.com/help/idea/remote-development-overview.html) 上下文中有效。
当客户端断开连接时，凭据将被清除，从而阻止对用户行为的进一步操作。

> `getAsync()` 和 `Ephemeral`API 正在开发中，属于实验性功能。
> 此功能目前仅在 Kotlin 中可用。
>
> 其某些方面在未来版本中可能会发生变化。
>
{style="warning" title="实验性功能"}

## 存储 {id="storage"}

默认存储格式取决于操作系统。

| OS      | 存储                                               |
|---------|-------------------------------------------------------|
| Windows | 文件格式为 [KeePass][Windows]                     |
| macOS   | 使用 [Security Framework][macOS] 的钥匙串            |
| Linux   | [Secret Service API][linux] 使用 [libsecret][linux2] |

[Windows]: https://keepass.info
[macOS]: https://developer.apple.com/documentation/security/keychain_services
[linux]: https://specifications.freedesktop.org/secret-service-spec/latest/
[linux2]: https://wiki.gnome.org/Projects/Libsecret

用户可以覆盖默认行为 <ui-path>Settings | Appearance & Behavior | System Settings | Passwords</ui-path>。

### 远程开发环境中的存储 {id="storage-in-remote-development-context"}

自 2025.3 版本起，凭据将透明地重定向至前端，并根据本地环境和设置进行存储，例如 KeePass 或 macOS 钥匙串。

在 2025.3 版本之前，凭据以明文形式存储在后端。
