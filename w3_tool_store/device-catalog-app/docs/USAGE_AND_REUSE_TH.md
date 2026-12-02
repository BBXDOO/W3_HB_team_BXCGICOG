# Device Catalog App — คู่มือใช้งานและประยุกต์ใช้

OWNER / ผู้มอบหมาย : BBX19  
MAKER / ผู้ดำเนินการ : ChatGPT (GPT-6.2)  
วันที่ : 2026-12-02 (Asia/Bangkok)  
เป้าหมาย : สำหรับใช้ในการสร้าง หรือการประยุกต์ใช้งานอย่างสร้างสรรค์

## 1. คืออะไร

Android Device Universe เป็นแอป Android แบบ offline สำหรับสำรวจข้อมูลอุปกรณ์จาก Google Play Android Device Catalog สำเนานี้เก็บไว้ใน W3 Tool Store เพื่อศึกษาและพัฒนาอย่างอิสระ ไม่ใช่ส่วนหนึ่งของ W3 Runtime ดู [ที่มาและขอบเขต](../W3_SOURCE_ORIGIN.md) และ [README ต้นทางที่คงไว้](../README.md#android-device-universe)

## 2. ใช้ทำอะไร

ค้นหาและกรองอุปกรณ์ตามผู้ผลิต ประเภท RAM และ SDK; อ่านสเปก ABI, OpenGL ES, หน้าจอ; เปรียบเทียบอุปกรณ์; สำรวจสถิติและเล่นแบบทดสอบความรู้ ตัวอย่าง: ค้นหารุ่นโทรศัพท์ เปิดรายละเอียด แล้วเปรียบเทียบกับอีกรุ่นเพื่อศึกษาเงื่อนไขความเข้ากันได้ของแอป ข้อมูลเป็น snapshot ไม่ใช่การวัดฮาร์ดแวร์เครื่องปัจจุบัน

### เริ่มใช้งานซอร์ส

ใช้ Android Studio เปิดโฟลเดอร์ device-catalog-app เป็น Gradle project แยก ตาม README ต้นทางต้องใช้ JDK 21+ และ Android SDK 37 (minSdk 28) จาก Git root:

```bash
cd w3_tool_store/device-catalog-app
./gradlew testDebugUnitTest lintDebug assembleDebug
```

เลือก emulator หรืออุปกรณ์ Android ที่รองรับแล้ว Run โมดูล app ใน Android Studio ตรวจ dependencies และสิทธิของแอปก่อนติดตั้ง คำสั่งนี้อ้างอิง upstream ยังไม่ได้รันใน W3; ไม่รับรองว่า build ผ่านหรือทำงานบน Termux โดยตรง

## 3. ส่วนประกอบสำคัญ

| ส่วน | หน้าที่ |
|---|---|
| [app](../app/) | Android application และจุดเริ่มต้น |
| [core/database](../core/database/) | Room, DAO, entity และความสัมพันธ์ |
| [core/data](../core/data/) | Repository, Paging 3 และการค้นหา |
| [core/model](../core/model/) | Domain model |
| [core/designsystem](../core/designsystem/README.md), [core/ui](../core/ui/) | Compose / Material 3 และ UI ที่ใช้ร่วมกัน |
| [core/di](../core/di/README.md), [core/navigation](../core/navigation/) | Metro DI และ navigation |
| [feature](../feature/) | Catalog, details, comparison, statistics, quizzes, onboarding, settings |
| [core/testing](../core/testing/README.md), [benchmarks](../benchmarks/README.md), [lint](../lint/) | Fakes, tests, benchmark และ lint |
| [build-logic](../build-logic/), [settings.gradle.kts](../settings.gradle.kts) | Gradle convention plugins และรายการ modules |

เส้นทางข้อมูลเชิงแนวคิด: Room DAO → AndroidDeviceRepository → Flow/PagingData → Circuit Presenter → Compose UI. ไม่ใช่การเชื่อมต่อ W3DB หรือ W3-API

## 4. ส่วนที่นำไปใช้ต่อได้ + ตัวอย่าง

### 4.1 Catalog และ Search

อ่าน [AndroidDeviceRepository.kt](../core/data/src/main/kotlin/dev/hossain/devicecatalog/core/data/AndroidDeviceRepository.kt) เพื่อศึกษาการแบ่งหน้าและค้นหา นำแนวทางไปสร้าง inventory หรือ catalog เครื่องมือของตนเองได้ ตัวอย่าง Kotlin ภายในโปรเจกต์ที่มี repository ผ่าน DI แล้ว:

```kotlin
val results = repository.getPagedDevicesBySearch("Pixel")
val all = repository.searchDevices("Samsung")
```

ผลเป็น Flow ต้อง collect ใน lifecycle ที่เหมาะสม; ต้องมี DAO, Room schema, models, dependencies และ mapping ที่สอดคล้องกัน ไม่ใช่ไฟล์ standalone. ตรวจกรณี RAM แบบช่วงและความถูกต้องของข้อมูลก่อนนำไปตัดสินความเข้ากันได้

### 4.2 Design System

นำแนวคิด theme, typography, components และ accessibility ไปสร้างหน้าจอเครื่องมืออื่น ตัวอย่างจาก API ที่อธิบายใน [Design System README](../core/designsystem/README.md):

```kotlin
@Composable
fun ToolScreen() {
    DeviceCatalogAppTheme {
        DeviceCatalogButton(onClick = { /* open catalog */ }) {
            Text("Open catalog")
        }
    }
}
```

ต้อง import Compose และ components/theme จาก module ที่เกี่ยวข้อง พร้อม resource และ dependency; หากนำไปโครงการใหม่ให้ตรวจสิทธิของฟอนต์ ไอคอน และภาพก่อน

### 4.3 Test doubles

ใช้แนวทาง fake DAO และ sample factory จาก [Testing README](../core/testing/README.md) เพื่อทดสอบ catalog โดยไม่พึ่งฐานข้อมูลจริง ตัวอย่างใน coroutine test:

```kotlin
val fakeDao = FakeAndroidDeviceDao()
fakeDao.setDevices(TestDeviceFactory.createSampleDevicesWithRelations())
val devices = fakeDao.getAllDevicesWithRelations().first()
```

เพิ่ม testImplementation(project(":core:testing")) เมื่ออยู่ใน Gradle project เดียวกัน ตรวจ import และเวอร์ชัน Java; เอกสาร testing ต้นทางระบุข้อจำกัด Java compatibility ใน CI ซึ่งอาจไม่ตรงกับข้อกำหนด JDK ล่าสุดใน README หลัก ต้องตรวจด้วยการ build จริง

### 4.4 แนวทางสร้างสรรค์เพิ่มเติม (ข้อเสนอ ไม่ใช่ฟีเจอร์ที่สร้างแล้ว)

- สร้าง catalog เครื่องมือ W3 โดยใช้รูปแบบ search/filter/paging กับ schema ใหม่ของตนเอง
- สร้าง dashboard เปรียบเทียบคุณสมบัติอุปกรณ์สำหรับวางแผน Android testing
- ประยุกต์แนวคิด quiz เป็นสื่อเรียนรู้เรื่องฮาร์ดแวร์หรือระบบ W3

เริ่มจากคัดลอกเฉพาะส่วนที่จำเป็นไป sandbox แยก ตรวจ dependency graph และ license แล้วเขียน test ของงานใหม่ ไม่เชื่อม W3 Runtime หรือเพิ่มสิทธิอัตโนมัติ

## 5. ขอบเขตและหลักฐาน

ต้นทาง [hossain-khan/device-catalog-app](https://github.com/hossain-khan/device-catalog-app/tree/2babe80ec3261acc7af675153482c0bf3666cd29), MIT [LICENSE](../LICENSE); รักษา copyright และ notices เดิม ตรวจสิทธิ dataset และ third-party assets แยกก่อนเผยแพร่ ห้ามใช้ debug keystore สำหรับ production signing. ตัวอย่างเป็นแนวทางจาก source/README ไม่ได้ compile หรือทดสอบใหม่ในรอบจัดทำเอกสาร
